# ================================================================ lights
sun_d = bpy.data.lights.new("sun", "SUN"); sun_d.angle = math.radians(5)
tryset(sun_d, "shadow_maximum_resolution", 0.012)
sun = link(bpy.data.objects.new("sun", sun_d)); sun.rotation_mode = "QUATERNION"
fill_d = bpy.data.lights.new("fill", "AREA"); fill_d.color = srgb("#8FA6FF"); fill_d.size = 14; fill_d.use_shadow = False
fo = link(bpy.data.objects.new("fill", fill_d)); fo.location = (0, -7, 6); fo.rotation_euler = (math.radians(62), 0, 0)
w = bpy.data.worlds.new("world"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes.get("Background")
FOG = None
