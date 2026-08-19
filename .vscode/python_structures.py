#Assignement 1
def assignement_1():
 import math
 sample_list = [2, 3, 6]
 result = math.prod(sample_list)
 print(result)

#Assignement 2
def assignement_2():
 sample_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
 sample_list.sort(key=lambda x: x[-1])
 print(sample_list)

 #Assignement 3
 def assignement_3():
  from collections import Counter
  d1= {'a': 100, 'b': 200, 'c': 300}
  d2= {'a': 300, 'b': 200, 'c': 400}
  result = dict(Counter(d1) + Counter(d2))
  print(result)

  #Assignement 4
  def assignement_4():
   n = 8
   result = {i: i * i for i in range(1, n + 1)}
   print(result)

   #Assignement 5
   def assignement_5():
    sample_list = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
    sorted_list = sorted(sample_list, key=lambda x: float(x[1]), reverse=True)
    print(sorted_list)

    #Assignement 6
    def assignement_6():
     my_set = {0, 1, 2, 3, 4}
     print("initial set:", my_set)
     for item in my_set:
      print(item)
     my_set.add(5)
     my_set.update([6, 7])
     print("Set after adding elements:", my_set)
     my_set.remove(0)
     my_set.discard(10)
     print("Set after removing elements:", my_set)