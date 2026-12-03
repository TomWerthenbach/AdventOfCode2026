data = "ooboyyvrobrvrbyrbovvorvvryyovvvbyroyooorbvrvvvyobbbbvoobyooyoyvovovbovyrbyrbyoyvroooboobooovovyoorooryovbvyorrvyrvyybbbyboyvvooovybrbyobbybovvrvvroyvbyrryvvyboyyyvyobvrooorryroyrbovrorrorvovobvooyvobyoryyrboyvbyrvyvbvrbybvovoyyyvoorroryrrvvoyryvoyyryvbyvrvobyobbvbovrvroyyoovvvboyoyvvorobvyoobyoyovovbovrbrbyyvvvvbovbbvrrbovvyovyoorrobbvvvryrvvoooooobovvrrvyboobyobrbvrrvrbovryrvborybyvyroovvvrovbybyryoyooorroybyooyyvoyoroooovyvvybvrobvobyvbvoybbboyvbbboybrvryrybooyryrvobrryybvobvyobobvovbbvbvoyovryvooybvbooboovyrroovoyybyyvvyrovobyoobovrbvyoorovbooboroybyvrbbyrobyybyrbobvvooobovbooobrbovorvyrbrbbvooovyyooovvrbrovybvoyvroryborovoroovbbvvobrrybvrobvvrrrobvoobvobovvroyrobvbovoovoyrovoboovyoovrybobrrooyovvrboryrooyyvyrobbovvboorvvrrooyyrvryvbbvbrroyryyyoovyoyyvvboyoybobyvrooyvvoyobooybybvbvoovbbrvyyorybobrvvoyvbrrybvbyobroyvrooyybbrvvbrovyybyvbovoovvbrbyvroovryrbbrbybyyorvoyryrbrorvvyyyrvryvboyoyyyoyvvvbvrvorboooyyvrbrbybyvbovoyryyvorrybvvbovobvbrvyrvoryryyvoovbvyoorrrbbryvvvrovobrvbvrorvbbobyryorvvryvvryoovvbrbvrorbrroyorrbvyvoyrrobrbbobyybboobyoovyvoobrbovyyyrroovyoyrvbr" 
order = "roygbv"

summe = (order.index(data[0]) - order.index("r")) % 6
count = 0
first = data[0]
for i in range(1,len(data)):
    second = data[i]
    count += 1
    if (first == second):
        summe += 6
        print(first, second, 6, count)
    else:
        summe += (order.index(second) - order.index(first)) % 6
        print(first, second, (order.index(second) - order.index(first)) % 6, count)
    first = data[i]
print(len(data))
print(summe)