import maya.cmds as cmds

def get_objects():
    mesh = cmds.ls(type="mesh",long=True)
    objlist = []
    for am in mesh:
        obj = cmds.listRelatives(am,parent=True,fullPath=True)
        objlist.append(obj[0])
    return objlist