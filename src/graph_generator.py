import networkx as nx
import matplotlib.pyplot as plt
import random
import string


def generate(_connected, _density):
    n = random.randint(5,16)
    nodes = []
    for i in range(n):
        c=1
        while c==1:
            letter = random.choice(string.ascii_letters).capitalize()
            if letter not in nodes:
                nodes.append(letter)
                c=0

    G=nx.Graph()
    G.add_nodes_from(nodes)

    connected = _connected
    density = _density

    if density=="low":
        p=0.2
    elif density=="medium":
        p=0.4
    elif density=="high":
        p=0.6

    def idk(group):
        for i in range (len(group)-1):
            weight = random.randint(1,10)
            G.add_edge(group[i], group[i+1], weight = weight)


        for i in range(len(group)):
            for j in range(i+1, len(group)):
                if random.random()<p:
                    weight = random.randint(1,10)
                    G.add_edge(group[i],group[j],weight = weight)



    if connected:
        temp = nodes.copy()
        random.shuffle(temp)

        cur = temp[0]

        idk(temp)

    else:
        if(n//4==1):
            temp = nodes.copy()
            random.shuffle(temp)
            
            idk(temp)

        elif(n//4==2):
            temp = nodes.copy()
            random.shuffle(temp)

            one=[]
            two=[]
            for i in range (n):
                if(i%2==0):
                    one.append(temp[i])
                else:
                    two.append(temp[i])

            random.shuffle(one)
            random.shuffle(two)

            idk(one)
            idk(two)

            
        elif(n//4==3):
            temp = nodes.copy()
            random.shuffle(temp)

            one=[]
            two=[]
            three=[]
            for i in range (n):
                if(i%3==0):
                    one.append(temp[i])
                elif(i%3==1):
                    three.append(temp[i])
                else:
                    two.append(temp[i])

            idk(one)
            idk(two)
            idk(three)


        elif(n//4==4):
            temp = nodes.copy()
            random.shuffle(temp)

            one=[]
            two=[]
            three=[]
            four=[]
            for i in range (n):
                if(i%4==0):
                    one.append(temp[i])
                elif(i%4==1):
                    three.append(temp[i])
                elif(i%4==2):
                    two.append(temp[i])
                else:
                    four.append(temp[i])

            idk(one)
            idk(two)
            idk(three)
            idk(four)

    start=nodes[0]

    return G,start, nodes
