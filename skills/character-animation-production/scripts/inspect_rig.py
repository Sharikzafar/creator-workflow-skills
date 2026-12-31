"""Run with Blender after opening a trusted local editable source. No save or render."""
import bpy,json
out={"file":bpy.data.filepath,"armatures":[],"shapeKeys":[],"actions":[a.name for a in bpy.data.actions],"meshCount":sum(o.type=="MESH" for o in bpy.data.objects)}
for o in bpy.data.objects:
    if o.type=="ARMATURE":out["armatures"].append({"name":o.name,"boneCount":len(o.data.bones),"bones":[b.name for b in o.data.bones]})
    if o.type=="MESH" and o.data.shape_keys:out["shapeKeys"].append({"mesh":o.name,"keys":[b.name for b in o.data.shape_keys.key_blocks]})
print("RIG_INSPECTION_JSON "+json.dumps(out))
