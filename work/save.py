# Export prototype mesh once, then encode transforms as EXT_mesh_gpu_instancing.
bpy.ops.export_scene.gltf(filepath=os.path.abspath('base.glb'),export_format='GLB',export_animations=False,export_yup=True,export_vertex_color='ACTIVE',export_cameras=False, export_lights=False)
log('glb')
for n,items in groups.items():
 for proto in protos[n]:
  coll=proto.users_collection[0]
  for j,(x,y,z,a,s,h) in enumerate(items):
   ob=bpy.data.objects.new(proto.name,proto.data) if j else proto
   if j:coll.objects.link(ob)
   ob.location=(x,y,z);ob.rotation_euler[2]=a;ob.scale=(s,s,h)
sun=bpy.data.lights.new('夏日午后','SUN');sun.energy=2.6;sun.angle=.052
ob=bpy.data.objects.new('Sun',sun);S.collection.objects.link(ob);ob.rotation_euler=(.55,-.42,-.13)
cam=bpy.data.cameras.new('俯瞰');cam.clip_end=15000;cam.lens=46
co=bpy.data.objects.new('CAM_Aerial',cam);S.collection.objects.link(co);S.camera=co
co.location=(135,-1250,980);co.rotation_euler=(Vector((-115,396,12))-co.location).to_track_quat('-Z','Y').to_euler()
for name,loc,aim in [('正门',(-25,-45,1.765),(-23,2,7.53)),('泰山广场',(-16.5,131,1.994),(-13.7,185,8.6)),('图书信息中心',(-6.1,349.5,1.78),(-2.3,434,34.2))]:
 human=bpy.data.cameras.new('行人 · '+name);human.lens=21.5;human.clip_start=.08;human.clip_end=12000
 visit=bpy.data.objects.new('CAM_Walk_'+name,human);S.collection.objects.link(visit)
 visit.location=loc;visit.rotation_euler=(Vector(aim)-visit.location).to_track_quat('-Z','Y').to_euler()
world=bpy.data.worlds.new('Day');world.use_nodes=True;S.world=world
bg=next(n for n in world.node_tree.nodes if n.type=='BACKGROUND')
bg.inputs['Color'].default_value=(.66,.81,1,1);bg.inputs['Strength'].default_value=.68
S['Map']='© OpenStreetMap contributors, ODbL https://www.openstreetmap.org/copyright'
S['Scale']='1 m / local coordinates. Approximate visual reconstruction, Qingdao.'
S.render.resolution_x=1920;S.render.resolution_y=1080;S.render.resolution_percentage=100
for sc in bpy.data.screens:
 for area in sc.areas:
  if area.type=='VIEW_3D':
   v=area.spaces.active;v.clip_end=16000;v.clip_start=.5;v.overlay.show_overlays=False;v.shading.color_type='VERTEX'
   v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=8
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('../outputs/SDUST.blend'),compress=True)
log('saved',len(S.objects))
