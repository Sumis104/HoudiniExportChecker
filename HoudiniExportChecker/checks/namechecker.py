import maya.cmds as cmds
import re
from houdini_export_checker.result import CheckResult, Judge

def namechecker(fullpath):
    passpattern = r"^[a-zA-Z]+([a-zA-Z0-9_])*$"
    result = []
    for ao in fullpath:
        obj_name = ao.split("|")[-1]
        if not re.fullmatch(passpattern,obj_name):
            result.append(CheckResult(objname=ao, checkitem="Name", judge=Judge.ERROR, problem="Invalid name in Houdini", fix="Change Name"))
    return result

        

