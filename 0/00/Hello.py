ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# list
ft_list[1] = 'World!'
# tuple
v1, v2 = ft_tuple
v2 = 'France!'
del ft_tuple
ft_tuple = (v1, v2)
# Set
ft_set.discard('tutu!')
ft_set.add('Paris!')
# Dict
ft_dict["Hello"] = "42Paris!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)