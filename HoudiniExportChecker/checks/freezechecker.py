import cmds.maya as cmds
from HoudiniExportChecker.result import CheckResult, Judge

def freezechecker(fullpath):
    problem = []
    for ao in fullpath :
        obj_name = ao.split("|")[-1]
        translate = cmds.getAttr(obj_name+".translate")[0]
        scale= cmds.getAttr(obj_name+".scale")[0]
        rotate = cmds.getAttr(obj_name+".rotate")[0]
        if(translate!=(0,0,0) or scale!=(1,1,1) or rotate!=(0,0,0)):
            result.append(CheckResult(objname=ao, checkitem="Freeze", judge=Judge.WARNING, problem="Transformations are not frozen", fix="Freeze Transformations"))
