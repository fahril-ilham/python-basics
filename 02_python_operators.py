# Operand & Operator
## Operand: nilai asal yang akan diproses
## Operator: simbol untuk mendapatkan hasil olahan
hasil = 6/3 # 6 dan 3 adalah operand sedangkan simbol / adalah operator pembagian
print("Hasil 6 dibagi 3:", hasil)

# Jenis-Jenis Operator
## Operator Unary: hanya memiliki 1 operand
unary = +10
print(unary)
unary2 = -4
print(unary2)

## Operator Binary: menggunakan 2 operand
binary = 4*4
print(binary)

## Operator Ternary: menggunakan 3 operand

## Operator Aritmatika / Operator Matematika
penambahan = 3+7 # operator penambahan (+)
print("3 ditambah 7:", penambahan)
pengurangan = 9-4 # operator pengurangan (-)
print("9 dikurang 4:", pengurangan)
perkalian = 5*6 # operator perkalian (*)
print("5 dikali 6:", perkalian)
pembagian = 12/4 # operator pembagian (/)
print("12 dibagi 4:", pembagian)
floor_division = 11//5 # operator floor division (//), menghasilkan hasil bagi angka bulat
print("11 // 5:", floor_division)
pangkat = 2**8 # operator pangkat (**)
print("2 pangkat 8:", pangkat)
modulus = 20%7 # operator modulus (%), menghasilkan sisa pembagian
print("20 % 7:", modulus)

## Operator Perbandingan: membandingkan nilai 2 operand, menghasilkan tipe data boolean (True atau False)
operator1 = 5 == 6 # operator sama dengan
print("5 == 6:", operator1)
operator2 = "baju" != "kemeja" # operator tidak sama dengan
print("baju != kemeja:", operator2)
operator3 = 10 < 8 # operator kurang dari
print("10 < 8:", operator3)
operator4 = 8 > 3 # operator lebih dari
print("8 > 3:", operator4)
operator5 = 12 >= 10 # operator lebih dari atau sama dengan
print("12 >= 10:", operator5)
operator6 = 4 <= 3 # operator kurang dari atau sama dengan
print("4 <= 3:", operator6)

## Operator Logika: membandingkan sebuah kondisi yang menghasilkan True atau False
isLogin = True
isAdmin = False
print(isLogin and isAdmin) # operator and
print(isLogin or isAdmin) # operator or
print(not isLogin) # operator not

## Operator Gabungan: menggabungkan salah satu operator aritmatika dengan assignment operator (=)
num = 20
num += 10 # operator penambahan (+)
print(num)
num -= 10 # operator pengurangan (-)
print(num)
num *= 10 # operator perkalian (*)
print(num)
num /= 10 # operator pembagian (/)
print(num)
num **= 10 # operator pangkat (**)
print(num)
num %= 10 # operator modulus (%)
print(num)

## Operator Membership: untuk mengetahui apakah sebuah data terdapat di dalam list atau sequence
in_operator = "apel" in ["apel", "pisang", "mangga"]
print(in_operator)
not_in_operator = "20" not in "Pria itu berumur 20"
print(not_in_operator)

## Operator Identity: mengecek apakah dua variabel sama persis identitas/alamat memori
is_operator = type("5") is int
print(is_operator)
a = [1, 2, 3]
b = [1, 2, 3]
is_not_operator = a is not b
print(is_not_operator)

## Precedence Operator: mengatur urutan operator yang akan dievaluasi terlebih dulu
### 1. Parentheses ()
### 2. Exponentiation **
### 3. Unary -, + 
### 4. Multiplication *, Division /, Floor Division //, Modulus %
### 5. Addition +, Substraction -
### 6. Bitwise Shifts <<, >>
### 7. Bitwise AND &
### 8. Bitwise XOR ^
### 9. Bitwise OR |
### 10. Comparison Operators ==, !=, >, <, >=, <=, is, is not, in, not in
### 11. Boolean NOT not
### 12. Boolean AND and
### 13. Boolean OR or

