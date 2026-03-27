def make_initials_v2(txt,is_first_last = False):
    pts = txt.split()
    init = ""
    if not is_first_last:
        for pt in pts:
            init += pt[0]
        return init.upper()
    else:
       return (pts[0][0] + pts[len(pts)-1][0]).upper()

