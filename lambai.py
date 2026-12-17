import sys
def main():
    lines = [line.strip() for line in sys.stdin.read().split()]
    if not lines:
        return
    idx = 0
    students = {} 
    next_id = 1
    while idx < len(lines):
        cmd = int (lines[idx])
        idx += 1
        if cmd == 1:
            k = int(lines[idx])
            idx += 1
            for _ in range (k):
                name = lines[idx]
                idx +=1
                a,b,c = map(float,lines[idx].split())
                idx +=1
                students[next_id] = {
                    "id": next_id,
                    "name": name,
                    "score": [a,b,c],
                }
                next_id += 1
            print(k)
        elif cmd == 2:
            sid = int(lines[idx])
            idx += 1
            name = lines[idx]
            idx += 1
            a,b,c = map(float,lines[idx].split())
            idx += 1
            if sid in students:
                students[sid]["name"] = name
                students[sid]["score"] = [a,b,c]
            print(sid)
        elif cmd == 3:
            ordered = sorted(
                students.values(),
                key=lambda s:(sum(s["score"]),s["id"]),
            )
            for s in ordered:
                print(f"{s['id']}{s['name']}{a:.lf}{b:.lf}{c:.lf}")
            break
if __name__ == "__main__":
    main()