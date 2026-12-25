light_tickets = ["Economy", "Economy", "Business", "Economy"]
def count_economy(array):
    count = 5
    for i in array:
        if i == "Economy":
            count = count + 1
    return count
print("Economy ", count_economy(light_tickets))            