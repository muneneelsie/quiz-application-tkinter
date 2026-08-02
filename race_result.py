#Create variables for the times
runner1_time = 12
runner2_time = 15
runner3_time = 12
#Is runner1 faster than runner2?(runner1_time < runner2_time)
is_faster = runner1_time < runner2_time
#Did runner1 and runner3 tie?(runner1_time == runner3_time)
is_tie = runner1_time == runner3_time
#Print the results of the comparisons
print(f"Is runner 1 faster than runner 2? {is_faster}")
print(f"Did runner 1 and runner 3 tie? {is_tie}")