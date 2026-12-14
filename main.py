import os, bisect;
file, = os.listdir('/input');
for line in list(open('/input/' + file)) [2::2]:
    n = []
    for value in map(int, line.split()):
        n [(i:= bisect.bisect(n, value)): i + 1] = value + 1,
    print(len(n), file = open('/output/' + file[:-2] + 'out', 'a'))