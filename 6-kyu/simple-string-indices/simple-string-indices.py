def solve(st: str, idx: int) -> int:
    idxx = -1
    if st[idx] != "(":
        return idxx
    
    opened = 0
    for i in range(idx, len(st)):
        if st[i] == "(":
            opened += 1
        elif st[i] == ")":
            opened -= 1
        
        if opened == 0:
            idxx = i
            break
    
    return idxx
​
​