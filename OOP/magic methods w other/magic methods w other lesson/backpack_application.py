import backpack_object_student as b


sophie_pack = b.Backpack('blue', 25, True, True)
kia_pack = b.Backpack('black', 30, False, True)
sal_pack = b.Backpack('red', 25, True, True)
jerri_pack = b.Backpack('green', 45, True, False)

list_items = ['pencil', 'pen', 'scarf', 'hot dog']
for item in list_items:
    kia_pack += item
    sophie_pack += item


print(kia_pack)
print(sophie_pack)

print('\n')

list_bp = [kia_pack, sophie_pack]
print(list_bp)

item = 'pencil'

print(item in kia_pack)

for item in kia_pack:
    print(item)

kia_pack -= 'pencil'

for item in kia_pack:
    print(item)

new_pack = kia_pack + sophie_pack
print('/n')
print(new_pack)



