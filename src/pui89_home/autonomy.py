"""AI HOME local autonomy reference stack.

Software-only deterministic components. No ROS driver, camera/range sensor,
motor control, safety-rated function, physical SLAM, or actuator authority.
All outputs are plans/proposals for a separately verified supervisor.
"""
from __future__ import annotations
from collections import deque
from dataclasses import dataclass, field
from enum import Enum
from heapq import heappop, heappush
from math import atan2, cos, hypot, isfinite, pi, sin
from statistics import mean
from time import monotonic
from typing import Iterable, Optional

@dataclass(frozen=True)
class Detection:
    label: str
    bbox: tuple[float,float,float,float]
    confidence: float
    timestamp_s: float

@dataclass
class _Track:
    track_id: int
    label: str
    bbox: tuple[float,float,float,float]
    last_seen_s: float
    hits: int = 1

def _iou(a,b):
    ax1,ay1,ax2,ay2=a; bx1,by1,bx2,by2=b
    iw=max(0.0,min(ax2,bx2)-max(ax1,bx1)); ih=max(0.0,min(ay2,by2)-max(ay1,by1))
    inter=iw*ih; union=(ax2-ax1)*(ay2-ay1)+(bx2-bx1)*(by2-by1)-inter
    return inter/union if union>0 else 0.0

class AnonymousTracker:
    """Ephemeral IoU tracker; IDs are random-session counters, never identity."""
    def __init__(self, max_age_s=1.5, iou_threshold=0.25):
        self.max_age_s=max_age_s; self.iou_threshold=iou_threshold
        self._tracks={}; self._next=1
    def update(self, detections: Iterable[Detection], now_s: float):
        if not isfinite(now_s): raise ValueError("now_s must be finite")
        for d in detections:
            if (not isinstance(d,Detection) or not d.label or len(d.bbox)!=4 or
                not all(isinstance(x,(int,float)) and not isinstance(x,bool) and isfinite(x) for x in (*d.bbox,d.confidence,d.timestamp_s)) or
                not 0<=d.confidence<=1 or not (0<=d.bbox[0]<d.bbox[2]<=1 and 0<=d.bbox[1]<d.bbox[3]<=1)):
                raise ValueError("invalid detection")
        self._tracks={k:v for k,v in self._tracks.items() if now_s-v.last_seen_s<=self.max_age_s}
        unmatched=set(self._tracks)
        for d in sorted(detections,key=lambda x:x.confidence,reverse=True):
            choices=[(_iou(self._tracks[k].bbox,d.bbox),k) for k in unmatched]
            score,k=max(choices,default=(0,None))
            if k is not None and score>=self.iou_threshold and self._tracks[k].label==d.label:
                t=self._tracks[k]; t.bbox=d.bbox; t.last_seen_s=now_s; t.hits+=1; unmatched.remove(k)
            else:
                k=self._next; self._next+=1
                self._tracks[k]=_Track(k,d.label,d.bbox,now_s)
        return tuple({"track_id":t.track_id,"class":t.label,"bbox":t.bbox,"age_s":max(0,now_s-t.last_seen_s),"hits":t.hits}
                     for t in sorted(self._tracks.values(),key=lambda x:x.track_id))
    def reset(self):
        self._tracks.clear(); self._next=1

@dataclass(frozen=True)
class Pose2D:
    x_m: float; y_m: float; yaw_rad: float
    def validate(self):
        values=(self.x_m,self.y_m,self.yaw_rad)
        if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v) for v in values):
            raise ValueError("pose must contain finite numeric values")

class OccupancyGrid:
    """2-D log-odds grid updated from externally estimated pose + range rays."""
    def __init__(self,width_m=15.0,height_m=10.0,resolution_m=0.05,origin_x_m=0.0,origin_y_m=0.0):
        if min(width_m,height_m,resolution_m)<=0: raise ValueError("grid dimensions must be positive")
        self.w=round(width_m/resolution_m); self.h=round(height_m/resolution_m)
        self.res=resolution_m; self.ox=origin_x_m; self.oy=origin_y_m
        self.cells=[[0.0 for _ in range(self.w)] for _ in range(self.h)]
    def _cell(self,x,y):
        ix=round((x-self.ox)/self.res); iy=round((y-self.oy)/self.res)
        return (ix,iy) if 0<=ix<self.w and 0<=iy<self.h else None
    def update_scan(self,pose:Pose2D,ranges_m:Iterable[float],angle_min_rad:float,angle_increment_rad:float,range_max_m:float):
        pose.validate()
        if not all(isfinite(v) for v in (angle_min_rad,angle_increment_rad,range_max_m)) or range_max_m<=0: raise ValueError("invalid scan metadata")
        updated=0
        for i,r in enumerate(ranges_m):
            if isinstance(r,bool) or not isinstance(r,(int,float)) or not isfinite(r) or r<=0: continue
            hit=r<range_max_m; dist=min(r,range_max_m); angle=pose.yaw_rad+angle_min_rad+i*angle_increment_rad
            steps=max(1,int(dist/(self.res*0.5)))
            for j in range(steps):
                d=dist*j/steps; c=self._cell(pose.x_m+d*cos(angle),pose.y_m+d*sin(angle))
                if c:
                    x,y=c; self.cells[y][x]=max(-4.0,self.cells[y][x]-0.35); updated+=1
            if hit:
                c=self._cell(pose.x_m+dist*cos(angle),pose.y_m+dist*sin(angle))
                if c:
                    x,y=c; self.cells[y][x]=min(4.0,self.cells[y][x]+0.85); updated+=1
        return {"updated_cells":updated,"occupied_cells":sum(v>0.7 for row in self.cells for v in row)}
    def is_occupied(self,cell):
        x,y=cell
        return not (0<=x<self.w and 0<=y<self.h) or self.cells[y][x]>0.7
    def is_known_free(self,cell):
        x,y=cell
        return 0<=x<self.w and 0<=y<self.h and self.cells[y][x]<-0.7
    def mark_free(self,cell):
        x,y=cell
        if not (0<=x<self.w and 0<=y<self.h): raise IndexError("cell outside grid")
        self.cells[y][x]=-1.0
    def snapshot(self):
        return tuple(tuple(1 if v>0.7 else -1 if v< -0.7 else 0 for v in row) for row in self.cells)

class AStarPlanner:
    def plan(self,grid:OccupancyGrid,start_xy,goal_xy,*,allow_unknown=False):
        start=grid._cell(*start_xy); goal=grid._cell(*goal_xy)
        if start is None or goal is None: return None
        if grid.is_occupied(start) or grid.is_occupied(goal): return None
        if not allow_unknown and (not grid.is_known_free(start) or not grid.is_known_free(goal)): return None
        frontier=[]; heappush(frontier,(0,start)); came={start:None}; cost={start:0}
        while frontier:
            _,cur=heappop(frontier)
            if cur==goal: break
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                nxt=(cur[0]+dx,cur[1]+dy)
                if grid.is_occupied(nxt) or (not allow_unknown and not grid.is_known_free(nxt)): continue
                if dx and dy:
                    side_a=(cur[0]+dx,cur[1]); side_b=(cur[0],cur[1]+dy)
                    if grid.is_occupied(side_a) or grid.is_occupied(side_b): continue
                    if not allow_unknown and (not grid.is_known_free(side_a) or not grid.is_known_free(side_b)): continue
                step=1.41421356 if dx and dy else 1.0
                new=cost[cur]+step
                if new<cost.get(nxt,float("inf")):
                    cost[nxt]=new; came[nxt]=cur
                    h=hypot(goal[0]-nxt[0],goal[1]-nxt[1])
                    heappush(frontier,(new+h,nxt))
        if goal not in came: return None
        path=[]; cur=goal
        while cur is not None: path.append((grid.ox+cur[0]*grid.res,grid.oy+cur[1]*grid.res)); cur=came[cur]
        return tuple(reversed(path))

@dataclass
class _Motion:
    x:float; y:float; t:float; vx:float=0.0; vy:float=0.0
class ConstantVelocityPredictor:
    def __init__(self,alpha=0.65,max_speed_mps=3.0):
        self.alpha=alpha; self.max_speed=max_speed_mps; self._state={}
    def update(self,track_id:int,x_m:float,y_m:float,t_s:float,horizon_s=1.0):
        if not all(isfinite(v) for v in (x_m,y_m,t_s,horizon_s)) or horizon_s<0: raise ValueError("invalid motion sample")
        prev=self._state.get(track_id)
        if prev and t_s>prev.t:
            dt=t_s-prev.t; vx=(x_m-prev.x)/dt; vy=(y_m-prev.y)/dt
            speed=hypot(vx,vy)
            if speed>self.max_speed: vx*=self.max_speed/speed; vy*=self.max_speed/speed
            vx=self.alpha*vx+(1-self.alpha)*prev.vx; vy=self.alpha*vy+(1-self.alpha)*prev.vy
        else: vx=vy=0.0
        self._state[track_id]=_Motion(x_m,y_m,t_s,vx,vy)
        return {"track_id":track_id,"velocity_mps":(vx,vy),"predicted_xy_m":(x_m+vx*horizon_s,y_m+vy*horizon_s),"horizon_s":horizon_s}
    def remove(self,track_id): self._state.pop(track_id,None)

@dataclass(frozen=True)
class PatrolWaypoint:
    waypoint_id:str; x_m:float; y_m:float; dwell_s:float=0.0; priority:int=1
class PatrolScheduler:
    def __init__(self,waypoints:Iterable[PatrolWaypoint],revisit_interval_s=900.0):
        self.waypoints=tuple(waypoints); self.revisit=revisit_interval_s; self.last_visit={}
        if len({w.waypoint_id for w in self.waypoints})!=len(self.waypoints): raise ValueError("duplicate waypoint")
        if self.revisit<=0: raise ValueError("revisit interval must be positive")
    def next_waypoint(self,now_s:float):
        if not isfinite(now_s): raise ValueError("invalid time")
        if not self.waypoints:return None
        def score(w):
            if w.waypoint_id not in self.last_visit:
                return (1, float("inf"), w.priority)
            elapsed=now_s-self.last_visit[w.waypoint_id]
            return (0, elapsed/self.revisit, w.priority)
        return max(self.waypoints,key=score)
    def mark_visited(self,waypoint_id,now_s):
        if waypoint_id not in {w.waypoint_id for w in self.waypoints}: raise KeyError(waypoint_id)
        if not isfinite(now_s): raise ValueError("invalid time")
        self.last_visit[waypoint_id]=now_s

class DockState(str,Enum):
    IDLE="IDLE"; SEARCH="SEARCH"; ALIGN="ALIGN"; APPROACH="APPROACH"; CONTACT="CONTACT"; CHARGING="CHARGING"; COMPLETE="COMPLETE"; FAULT="FAULT"
class DockingController:
    """Dock proposal state machine; does not command a motor or charger."""
    def __init__(self): self.state=DockState.IDLE
    def step(self,*,request:bool,beacon_seen:bool,alignment_error_m:Optional[float],contact:bool,charge_current_a:Optional[float],fault:bool=False):
        if (fault or any(type(v) is not bool for v in (request,beacon_seen,contact))
            or (alignment_error_m is not None and (isinstance(alignment_error_m,bool) or not isinstance(alignment_error_m,(int,float)) or not isfinite(alignment_error_m)))
            or (charge_current_a is not None and (isinstance(charge_current_a,bool) or not isinstance(charge_current_a,(int,float)) or not isfinite(charge_current_a)))):
            self.state=DockState.FAULT
        elif self.state in (DockState.IDLE,DockState.COMPLETE) and request:self.state=DockState.SEARCH
        elif self.state==DockState.SEARCH:
            if beacon_seen:self.state=DockState.ALIGN
        elif self.state==DockState.ALIGN:
            if alignment_error_m is None or not isfinite(alignment_error_m): self.state=DockState.FAULT
            elif abs(alignment_error_m)<0.03:self.state=DockState.APPROACH
        elif self.state==DockState.APPROACH:
            if contact:self.state=DockState.CONTACT
            elif not beacon_seen:self.state=DockState.SEARCH
        elif self.state==DockState.CONTACT:
            if charge_current_a is not None and isfinite(charge_current_a) and charge_current_a>0:self.state=DockState.CHARGING
            else:self.state=DockState.FAULT
        elif self.state==DockState.CHARGING:
            if charge_current_a is None or not isfinite(charge_current_a) or charge_current_a<=0:self.state=DockState.FAULT
        return {"state":self.state.value,"actuator_authority":False}
    def reset(self): self.state=DockState.IDLE

@dataclass(frozen=True)
class DiagnosticInput:
    sensor_health:dict[str,bool]; battery_voltage_v:Optional[float]; compute_temp_c:Optional[float]
    motor_faults:tuple[str,...]=(); watchdog_alive:bool=True
class SelfDiagnostics:
    def evaluate(self,d:DiagnosticInput):
        faults=[]
        if not d.sensor_health or any(type(v) is not bool or not v for v in d.sensor_health.values()): faults.append("SENSOR_HEALTH")
        if (isinstance(d.battery_voltage_v,bool) or not isinstance(d.battery_voltage_v,(int,float))
            or not isfinite(d.battery_voltage_v) or d.battery_voltage_v<=0):faults.append("BATTERY_TELEMETRY")
        if (isinstance(d.compute_temp_c,bool) or not isinstance(d.compute_temp_c,(int,float))
            or not isfinite(d.compute_temp_c) or d.compute_temp_c>=85):faults.append("COMPUTE_THERMAL")
        if d.motor_faults:faults.append("MOTOR_FAULT")
        if d.watchdog_alive is not True:faults.append("WATCHDOG")
        return {"status":"HEALTHY" if not faults else "DEGRADED_SAFE_HOLD","faults":tuple(faults),"actuator_authority":False}

class PerformanceMonitor:
    def __init__(self,window=256):
        if window<1:raise ValueError("window must be positive")
        self.window=window; self.samples={}
    def record(self,name:str,value:float,timestamp_s:float):
        if (not name or isinstance(value,bool) or not isinstance(value,(int,float)) or not isfinite(value)
            or isinstance(timestamp_s,bool) or not isinstance(timestamp_s,(int,float)) or not isfinite(timestamp_s)):
            raise ValueError("invalid metric")
        q=self.samples.setdefault(name,deque(maxlen=self.window)); q.append((timestamp_s,value))
    def summary(self):
        return {name:{"count":len(q),"mean":mean(v for _,v in q),"min":min(v for _,v in q),"max":max(v for _,v in q),"latest":q[-1][1]}
                for name,q in sorted(self.samples.items()) if q}

def camera_azimuth_coverage(sensor_yaw_fov_pairs):
    """Angular union coverage in degrees; idealized, no occlusion or vertical/FOV model."""
    intervals=[]
    for yaw,fov in sensor_yaw_fov_pairs:
        if (any(isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v) for v in (yaw,fov))
            or not 0<fov<=360): raise ValueError("invalid yaw/FOV")
        start=(yaw-fov/2)%360; end=(yaw+fov/2)%360
        intervals.extend([(start,end)] if start<=end else [(start,360),(0,end)])
    intervals.sort(); merged=[]
    for a,b in intervals:
        if not merged or a>merged[-1][1]:merged.append([a,b])
        else:merged[-1][1]=max(merged[-1][1],b)
    covered=sum(b-a for a,b in merged)
    gaps=[]
    if not merged:return {"coverage_deg":0.0,"coverage_fraction":0.0,"blind_gaps_deg":[(0.0,360.0)]}
    for i in range(len(merged)-1):gaps.append((merged[i][1],merged[i+1][0]))
    wrap=(merged[-1][1],merged[0][0]+360)
    if wrap[1]>wrap[0]:gaps.append(wrap)
    return {"coverage_deg":covered,"coverage_fraction":covered/360.0,"blind_gaps_deg":tuple(gaps)}

def simulate_floor_coverage(width_m:float,height_m:float,spacing_m:float=1.0):
    """Idealized boustrophedon waypoint grid coverage; ignores obstacles and localization error."""
    if not all(isfinite(v) and v>0 for v in (width_m,height_m,spacing_m)):raise ValueError("dimensions and spacing must be positive")
    nx=max(1,int((width_m+spacing_m-1e-9)//spacing_m)+1); ny=max(1,int((height_m+spacing_m-1e-9)//spacing_m)+1)
    points=[]
    for j in range(ny):
        xs=range(nx) if j%2==0 else range(nx-1,-1,-1)
        for i in xs:points.append((min(i*spacing_m,width_m),min(j*spacing_m,height_m)))
    return {"status":"SCENARIO_GENERATED_NOT_COVERAGE_VERIFIED","area_m2":width_m*height_m,
            "waypoint_count":len(points),"route_length_m":sum(hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(points,points[1:])),
            "nominal_grid_spacing_m":spacing_m,"coverage_fraction":None,"waypoints":tuple(points),
            "limitations":["No robot footprint or camera/sensor swath model.","No obstacles, furniture, dynamic objects, doors, no-go zones or missed waypoints.","No localization, wheel slip, battery, speed, dwell, revisit or physical coverage model."]}

class AIHomeRuntime:
    """Composition root for software-only status and planning; never drives actuators."""
    def __init__(self,grid:OccupancyGrid,patrol:PatrolScheduler):
        self.grid=grid; self.patrol=patrol; self.tracker=AnonymousTracker()
        self.predictor=ConstantVelocityPredictor(); self.planner=AStarPlanner()
        self.diagnostics=SelfDiagnostics(); self.docking=DockingController(); self.performance=PerformanceMonitor()
    def status(self,diagnostics:DiagnosticInput):
        health=self.diagnostics.evaluate(diagnostics)
        return {"status":"SAFE_HOLD" if health["status"]!="HEALTHY" else "MONITOR_ONLY",
                "health":health,"actuator_authority":False,
                "note":"Mapping pose is externally supplied; this composition does not implement SLAM pose estimation or motor control."}
