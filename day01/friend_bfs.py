
def print_all_griends(g,start):
    qu=[]
    done = set()
    qu.append(start)
    done.add(start)
    while qu:
        p=qu.pop(0)
        print(p)
        for x in g[p]:
            if x not in done:
                qu.append(x)
                done.add(x)

fr_info={
    'Summer':['John','Justin','Mike'],
    'John':['Summer','Justin'],
    'Justin':['John','Summer','Mike','May'],
    'Mike':['Summer','Justin'],
    'May':['Justin','Kim'],
    'Kim':['May'],
    'Tom':['Jerry'],
    'Jerry':['Tom'],

}
def print_all_friends_broken(g, start):

    qu = []

    # done 없이 실행 — 무한 반복 발생!

    qu.append(start)

    count = 0

    while qu and count < 20:   # 무한 루프 방지를 위해 20번만 실행

        p = qu.pop(0)

        print(p)

        for x in g[p]:

            qu.append(x)       # 중복 체크 없이 그냥 추가

        count += 1

print("=== done 없이 실행 (20번 제한) ===")

print_all_friends_broken(fr_info, 'Tom')


print("=== Summer의 모든 친구 ===")

print_all_griends(fr_info, 'Summer')

print()

print("=== Jerry의 모든 친구 ===")

print_all_griends(fr_info,'Jerry' )
