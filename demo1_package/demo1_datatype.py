print("hello world")

a=1
b=2.5

c=a+b

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

my_name="Bhavya"

print(my_name)
print(type(my_name))

print(my_name[1])

print(len(my_name))

print(my_name.upper())

colors=["red","green","yellow","blue"]

print(colors)
print(type(colors))
print(len(colors))

colors.append("blue")

print(colors)

colors.insert(0,"pink")

print(colors)

# colors.remove(colors[2])

signal=("red","yello","green")

print(signal)
print(type(signal))
print(len(signal))
print(signal[0])

res=()

print(type(res))

print(signal.count("red"))
print(len(signal))

check=True
print(check)
print(type(check))

emp_record={
    "id":101,
    "name":"abc",
    "role":"trainer",
    "mobile":[23575860,6977887]

}

print(emp_record)
print(type(emp_record))

print(emp_record["id"])
print(emp_record["name"])
print(emp_record["role"])
print(emp_record["mobile"])

smart_phone={
  "device_Name":"Samsung",
  "platform_name":"andriod",
  "platformVersion":11
}

print(smart_phone)
print(type(smart_phone))
print(smart_phone["device_Name"])
print(smart_phone["platform_name"])
print(smart_phone["platformVersion"])

output=len(signal)
print(output)