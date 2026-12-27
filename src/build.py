# python3 build.py in this folder writes ../index.html
s=open('v33.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
exec(open('court.py').read())
exec(open('gh.py').read())
exec(open('one.py').read())
exec(open('std.py').read())
exec(open('pier.py').read())
exec(open('stair.py').read())
exec(open('north.py').read())
exec(open('nav.py').read())
exec(open('slope.py').read())
exec(open('match.py').read())
exec(open('shots.py').read())
exec(open('cons.py').read())
exec(open('plan.py').read())
open(__import__('os').environ.get('OUT','../index.html'),'w').write(s)
