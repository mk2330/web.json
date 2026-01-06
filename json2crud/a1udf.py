import json

def getData(jsnfile):
    try:
        return json.load(open(jsnfile))
    except:
        return {"tbler": []}

def setData(data,jsnfile):
    try:
        fp=open(jsnfile,'w')
        json.dump(data,fp, indent=4)
        return True
    except:
        return False
