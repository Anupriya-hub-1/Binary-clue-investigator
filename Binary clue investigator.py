print("========================")
print("BINARY CLUE INVESTIGATOR")
print("========================")

#part 1 XOR identity and Equality

a=8
b=8

print("Part 1: XOR Identity and Equality")
print("a =", a)
print("b =", b)
print("a ^ a =", a ^ a)
print("a ^ 0 =", a ^ 0)

if (a ^ b) == 0:
    print("Both numbes are equal")
else:
    print("Both numbers are different")

#part 2 XOR cancellation

clues = [4,2,4,2,7]
xor_result=0

for clue in clues:
    xor_result = xor_result ^ clue
print("Part 2: XOR Cancellation")
print("Clues:", clues)
print("Final XOR Result:", xor_result)
print("Repeated clues cancel out, so the remainig clue is:", xor_result)

#part 3 one odd occuring number
numbers=[6, 5, 6, 2, 5, 9, 9]
odd_number=0

for number in numbers:
    odd_nuber = odd_number ^ number
print("Part 3: One Odd-Occurring Number")
print("NUmbers:", numbers)
print("Odd-Occurring number:", odd_number)

#part 4 XOR of two odd occurring numbers
pair_numbers = [3, 9, 3, 5, 5, 7]

xor_of_two = 0

for number in pair_numbers:
    xor_of_two = xor_of_two ^ number
print("Part 4: XOR of Two Odd-Occurring Numbers")
print("Numbers:", pair_numbers)
print("XOR of two odd-Occurring numbers:", xor_of_two)

#part 5 Splitting by the rightmost set bit
rightmost_set_bit = xor_of_two & -xor_of_two

first_odd=0
second_odd=0

for number in pair_numbers:
    if number & rightmost_set_bit:
        first_odd = first_odd ^ number
    else:
        second_odd = second_odd ^ number
print("Part 5: Splitting by the rightmost set bit")
print("Rightmost set bit:", rightmost_set_bit)
print("First odd-occurring number:", first_odd)
print("Second odd-occurring number:", second_odd)

#final summary

print("=================================")
print("BINARY CLUE INVESTIGATION SUMMARY")
print("=================================")
print("XOR Identity; a ^ a = 0")
print("XOR with Zero: a ^ 0 = a")
print("XOR cancellation removes repeated pairs")
print("One odd-occurring number found:", odd_number)
print("two odd_occurring numbers found:", first_odd, "and", second_odd)
print("=================================")
