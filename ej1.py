from fileinput import isfirstline

from matplotlib.style import context
from MRE import Job
root_path= './'
inputDir = root_path + "WordCount/input/"
outputDir = root_path + "WordCount/output/"

def fmap(key, value, context):
    words = value.split()
    context.write(context., len(words))
        
def fred(key, values, context):
    values = list(values)
    context.write(key, sum(values)/len(values))

job = Job(inputDir, outputDir, fmap, fred)
success = job.waitForCompletion()