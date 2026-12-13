import mymodule
print(mymodule.generate_full_name('Asabeneh', 'Yetayeh')) # Asabeneh Yetayeh

from mymodule import generate_full_name, sum_two_nums, person, gravity
print(generate_full_name('Asabneh','Yetayeh'))
print(sum_two_nums(1,9))
mass = 100
weight = mass * gravity
print(weight)
print(person['firstname'])

from mymodule import generate_full_name as fullname, sum_two_nums as total, person as p, gravity as g
print(fullname('Asabneh','Yetayeh'))
print(total(1, 9))
mass = 100 
weight = mass * g
print(weight)
print(p)
print(p['firstname'])

import random
def user_id_gen_by_user():
    random_id = random.randint(100000, 999999)
    return random_id

def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f'rgb({r},{g},{b})'

def list_of_hexa_colors():
    hexa_colors = []
    for _ in range(3):
        color = '#'
        for _ in range(6):
            color += random.choice('0123456789ABCDEF')
        hexa_colors.append(color)
    return hexa_colors

def list_of_rgb_colors():
    rgb_colors = []
    for _ in range(3):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        rgb_colors.append(f'rgb({r},{g},{b})')
    return rgb_colors

def generate_colors(color_type, number_of_colors):
    if color_type == 'hexa':
        return list_of_hexa_colors()[:number_of_colors]
    elif color_type == 'rgb':
        return list_of_rgb_colors()[:number_of_colors]
    else:
        return "Invalid color type. Please choose 'hexa' or 'rgb'."

def shuffle_list(input_list):
    random.shuffle(input_list)
    return input_list

def seven_unique_random_numbers():
    return random.sample(range(10), 7)