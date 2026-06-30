# UAS Teknik Kompilasi

**Nama:** Reinardus Di Caprio Kadju  
**Kelas:** 06TPLE003  
**NIM:** 231011400112  
**Mata Pelajaran:** Teknik Kompilasi

---

## 1. Konstruksi Sintaksis yang Dipilih

Konstruksi sintaksis yang dipilih adalah **percabangan atau kondisi `if-else`**.

### Contoh Source Code

```javascript
var x = 15;
var y;

if (x > 10) {
    y = x + 1;
} else {
    y = x - 1;
}
```

Konstruksi ini dipilih karena memiliki struktur yang jelas untuk direpresentasikan dalam tahapan kompilasi, yaitu:

1. Analisis leksikal
2. Analisis sintaksis
3. Analisis semantik
4. Generasi kode antara atau *Three-Address Code*

---

## 2. Pattern atau Pola Sintaks

Pola sintaks pada konstruksi `if-else` didefinisikan menggunakan pendekatan **Backus-Naur Form (BNF)** sederhana sebagai berikut:

```bnf
<if_stmt> ::= "if" "(" <condition> ")" "{" <statements> "}" "else" "{" <statements> "}"
<condition> ::= <identifier> <operator> <value>
<statements> ::= <identifier> "=" <expression> ";"
<expression> ::= <identifier> <arithmetic_operator> <value> | <value>
<identifier> ::= huruf atau kombinasi huruf dan angka
<operator> ::= ">" | "<" | ">=" | "<=" | "==" | "!="
<arithmetic_operator> ::= "+" | "-" | "*" | "/"
<value> ::= angka atau identifier
```

Berdasarkan pola di atas, struktur `if-else` harus diawali dengan keyword `if`, diikuti kondisi di dalam tanda kurung, kemudian blok statement di dalam kurung kurawal. Setelah itu terdapat keyword `else` yang juga memiliki blok statement sendiri.

---

## 3. Implementasi Program

Contoh di bawah menggunakan Python untuk menyimulasikan pembentukan **Abstract Syntax Tree (AST)** sederhana.

```python
class Node:
    pass


class NumberNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"{self.value}"


class BinOpNode(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"


def evaluate(node):
    if isinstance(node, NumberNode):
        return node.value

    if isinstance(node, BinOpNode):
        left_val = evaluate(node.left)
        right_val = evaluate(node.right)

        if node.op == '+':
            return left_val + right_val
        elif node.op == '-':
            return left_val - right_val
        elif node.op == '*':
            return left_val * right_val
        elif node.op == '/':
            return left_val / right_val


def print_tree(node, level=0, prefix="Root: "):
    if isinstance(node, NumberNode):
        print(" " * level + prefix + f"Num({node.value})")
    elif isinstance(node, BinOpNode):
        print(" " * level + prefix + f"Op({node.op})")
        print_tree(node.left, level + 1, "L-- ")
        print_tree(node.right, level + 1, "R-- ")


if __name__ == "__main__":
    node_5 = NumberNode(5)
    node_4 = NumberNode(4)
    mul_node = BinOpNode(node_5, '*', node_4)

    node_3 = NumberNode(3)
    ast_root = BinOpNode(node_3, '+', mul_node)

    print("=== Struktur Abstract Syntax Tree (AST) ===")
    print_tree(ast_root)
    print("-" * 40)

    hasil = evaluate(ast_root)
    print(f"Hasil Evaluasi AST: {hasil}")
```

---

## 4. Penjelasan Lengkap Implementasi Program

### 4.1 Konstruksi Sintaksis `if-else`

Struktur `if-else` dipilih karena merepresentasikan tahapan kompilasi secara ideal dan jelas, mulai dari:

#### a. Analisis Leksikal

Analisis leksikal memecah kode menjadi token, seperti:

```text
if, (, x, >, 10, )
```

#### b. Analisis Sintaksis

Analisis sintaksis memeriksa kesesuaian tata bahasa dan membentuk struktur pohon seperti **parse tree** atau **AST**.

#### c. Analisis Semantik

Analisis semantik memeriksa keabsahan makna atau tipe data ekspresi.

#### d. Generasi Kode Antara

Generasi kode antara mengubah kode menjadi format **Three-Address Code (TAC)** untuk kebutuhan optimasi.

---

### 4.2 Pattern atau Pola Sintaks

Untuk memeriksa keabsahan struktur `if-else` pada tahap analisis sintaksis, didefinisikan pola baku menggunakan **Backus-Naur Form (BNF)**.

Berdasarkan pola BNF tersebut, sebuah struktur percabangan wajib diawali dengan kata kunci `if`, diikuti oleh ekspresi kondisi di dalam kurung biasa, lalu blok pernyataan di dalam kurung kurawal. Setelah itu, wajib diikuti oleh kata kunci `else` yang juga memiliki blok pernyataannya sendiri.

---

### 4.3 Konsep Dasar AST

**Abstract Syntax Tree (AST)** atau **Pohon Sintaks Abstrak** adalah representasi struktur pohon dari kode sumber (*source code*) yang ditulis dalam suatu bahasa pemrograman.

AST membuang detail-detail sintaksis yang tidak memengaruhi logika eksekusi, seperti tanda kurung, titik koma, atau spasi. AST hanya berfokus pada hubungan hierarkis antar komponen instruksi kode.

Dalam program simulasi berbasis Python yang dibuat, AST digunakan untuk menyimulasikan cara kerja komponen **Parser** atau analisis sintaksis dan **Evaluator** atau analisis semantik/eksekusi pada operasi aritmatika yang terdapat di dalam ekspresi program.

---

### 4.4 Struktur Kelas Node

Program menggunakan pendekatan berbasis objek atau **Object-Oriented Programming (OOP)** dengan mendefinisikan beberapa kelas untuk membentuk struktur node atau simpul pada pohon.

#### a. `class Node`

`Node` merupakan kelas dasar atau **base class/parent class** yang bersifat abstrak. Kelas ini berfungsi sebagai fondasi utama bagi semua jenis simpul turunan dalam pohon AST.

#### b. `class NumberNode(Node)`

`NumberNode` merupakan kelas turunan yang merepresentasikan nilai konstan atau angka (*literal/value*). Node ini bertindak sebagai **leaf node** atau daun karena tidak memiliki cabang anak lagi di bawahnya.

Properti `self.value` menyimpan nilai numerik dari node tersebut.

#### c. `class BinOpNode(Node)`

`BinOpNode` merupakan kelas turunan yang merepresentasikan **Binary Operation**, yaitu operasi matematika yang membutuhkan dua operan, yaitu kiri dan kanan, serta sebuah operator.

Kelas ini memiliki tiga properti utama:

- `self.left`: menyimpan referensi ke sub-pohon atau node di sisi kiri.
- `self.op`: menyimpan operator aritmatika dalam bentuk teks, seperti `+`, `-`, `*`, atau `/`.
- `self.right`: menyimpan referensi ke sub-pohon atau node di sisi kanan.

Fungsi `__repr__` yang didefinisikan pada masing-masing kelas turunan berfungsi untuk mengembalikan representasi string yang rapi dan terbaca ketika objek node dicetak.

---

## 5. Algoritma Fungsi Utama

### 5.1 Fungsi `print_tree(node, level, prefix)`

Fungsi ini bertugas untuk melakukan visualisasi struktur pohon AST ke dalam konsol atau terminal secara rekursif.

Jika fungsi mendeteksi `NumberNode`, program akan langsung mencetak label `Num(...)` sesuai dengan tingkat kedalaman tingkatannya atau `level`.

Jika fungsi mendeteksi `BinOpNode`, program akan mencetak operatornya terlebih dahulu dengan format `Op(...)`. Setelah itu, program secara rekursif memanggil dirinya sendiri untuk mencetak cabang kiri `L--` dan cabang kanan `R--` dengan menambahkan tingkat kedalaman `level + 1`.

---

### 5.2 Fungsi `evaluate(node)`

Fungsi ini bertugas sebagai interpreter mini yang mengevaluasi nilai matematika dari pohon AST secara rekursif.

#### a. Basis Kasus atau Base Case

Jika node saat ini adalah `NumberNode`, fungsi langsung mengembalikan nilai numerik yang ada di dalamnya.

#### b. Langkah Rekursif

Jika node berupa `BinOpNode`, fungsi akan memanggil `evaluate()` secara mendalam ke sisi kiri `node.left` dan sisi kanan `node.right` untuk mendapatkan nilai akhirnya terlebih dahulu.

Setelah nilai kedua sisi didapatkan, program melakukan pencocokan kondisi menggunakan `if/elif` untuk mengeksekusi operasi matematika yang sesuai, seperti `+`, `-`, `*`, atau `/` terhadap nilai kiri dan kanan tersebut.

---

## 6. Simulasi Alur Eksekusi Program Utama

Pada blok utama program, dilakukan pembentukan struktur pohon AST secara manual untuk mengekspresikan perhitungan aritmatika:

```text
3 + (5 × 4)
```

### a. Inisialisasi Node Operasi Perkalian

`node_5` atau angka 5 dan `node_4` atau angka 4 dibuat, lalu digabungkan ke dalam `mul_node` dengan operator perkalian `*`.

Tahap ini merepresentasikan operasi:

```text
5 × 4
```

### b. Inisialisasi Root Node

`node_3` atau angka 3 dibuat, lalu digabungkan dengan `mul_node` yang telah dibuat sebelumnya ke dalam `ast_root` menggunakan operator penjumlahan `+`.

### c. Visualisasi Pohon

Fungsi `print_tree(ast_root)` dipanggil untuk menampilkan struktur hierarki pohon.

Operator `+` menjadi akar paling atas atau **root**, memiliki anak kiri angka 3, dan anak kanan berupa operasi perkalian `*`.

### d. Kalkulasi Akhir

Fungsi `evaluate(ast_root)` dijalankan. Sesuai aturan prioritas hierarki pohon, operasi perkalian dievaluasi terlebih dahulu:

```text
5 × 4 = 20
```

Kemudian hasilnya ditambahkan dengan nilai angka 3 pada node kiri:

```text
3 + 20 = 23
```

Sehingga menghasilkan output akhir:

```text
23
```

---

## Output Program

Jika program dijalankan, output yang muncul adalah sebagai berikut:

```text
=== Struktur Abstract Syntax Tree (AST) ===
Root: Op(+)
 L-- Num(3)
 R-- Op(*)
  L-- Num(5)
  R-- Num(4)
----------------------------------------
Hasil Evaluasi AST: 23
```
