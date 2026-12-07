# Praktikum TG02 Kelompok 15

| | |
| :--- | :--- |
| **Tugas** | Praktikum TG02 (Largest Monotonically Increasing Subsequence) |
| **Kelas** | Teori Graf (A) |
| **Anggota Kelompok** | *5025251152*	Dewa Ngakan Putu Sunyananda Triyanca <br> *5025251138*	Farrel Satria Mukti <br> *5025251178*	Fazli Irham Ramadhan Abdillah |

## A. Penjelasan Permasalahan (LIS)

Largest monotonically increasing subsequence (LIS) adalah deret bagian terpanjang dari sebuah urutan bilangan, dengan dua syarat:
* Subsequence, elemennya diambil dari deret asli dengan urutan posisi yang sama, tapi boleh loncat (tidak harus bersebelahan).
* Monotonically increasing, nilainya naik terus dari kiri ke kanan.

![](/img/contoh-lis.png)

Pada PPT TG02 halaman 3, diberikan contoh deret bilangan `4, 1, 13, 7, 0, 2, 8, 11, 3`. Dari deret bilangan tersebut, terbentuk sebuah tree yang setiap path dari root ke node mana pun adalah satu increasing subsequence.

Misal `1, 7, 8, 11`. Subsequence tersebut terbentuk berdasarkan dua syarat yakni diambil dari deret asli dengan urutan posisi yang sama (boleh loncat) dan nilainya naik terus dari kiri ke kanan. Jadi jika angka pertama dari subsequence adalah 1, maka nilai selanjutnya haruslah angka yang posisi aslinya (pada deret asli) berada di sebelah kanan dari angka 1 dan lebih besar dari angka 1.

![](/img/tugas.png)

Sehingga kali ini, akan dibuat program untuk menyelesaikan permasalahan "Largest monotonically increasing subsequence" (LIS). 

## B. Penyelesaian (Program)

Program yang dibuat untuk menyelesaikan permasalahan LIS akan menggunakan bahasa `python`. Program ini akan bekerja dengan menerima input berupa deret angka yang dipisahkan dengan spasi (bukan koma). Setelah input diterima, algoritma inti dari program akan bekerja untuk mencari semua kemungkinan subsequence yang bisa terbentuk dari deret angka yang telah diinput. Setelah algoritma dijalankan, hasil tree yang terbentuk dan increasing subsequence terpanjang akan ditampilkan.

Akan diberlakukan beberapa ketentuan pada program, yakni:
* Untuk n > 9, tree tidak akan ditampilkan karena ukuran tree yang terlalu besar.
* Jika ada beberapa LIS dengan panjang yang sama, maka semuanya akan ditampilkan.

Dikarenakan ketentuan pertama yakni untuk n > 9 tidak akan menampilkan tree, maka program ini nantinya akan memiliki 2 algoritma pencarian LIS.
* Menggunakan tree. Deret input dari user akan diselesaikan dalam bentuk tree, jadi LIS didapat dari path root-leaf node terpanjang.
* Menggunakan dynamic programming. Dikarenakan n > 9 tidak dibuatkan tree, jadi LIS tidak bisa didapatkan menggunakan panjang path root-leaf node. Sehingga LIS akan dicari menggunakan metode dynamic programming.

## C. Cara Menjalankan Program

Ikuti langkah-langkah berikut untuk menjalankan program python penyelesaian permasalahan "Largest monotonically increasing subsequence".

1. Prasyarat
* Python dengan versi 3.10 atau lebih baru.
* Tidak ada library tambahan yang digunakan, sehingga tidak perlu menjalankan `pip install`.

2. Clone repository ini dan masuk ke direktori
    ```bash
    git clone https://github.com/farrelsatria/tegraf-prak-tg02-kel15.git
    cd tegraf-prak-tg02-kel15
    ```

3. Jalankan file python 
    ```bash
    # tanpa venv
    python3 main.py

    # dengan venv
    python main.py
    ```
    *Dikarenakan tidak ada library yang digunakan pada program ini, penggunaan virtual environment (venv) bersifat opsional.*

4. Masukkan input sesuai dengan perintah dari program.
* Untuk n > 9, tree tidak akan ditampilkan karena ukuran tree yang terlalu besar.
* Nilai TREE_LIMIT dapat diubah pada bagian atas file program.

## D. Tabel Hasil Uji

|No|Input|Panjang LIS|Banyak LIS Ditemukan|Isi LIS <br> (Copy dari hasil program)|Keterangan|
|-|-|-|-|-|-|
|1|`4 1 13 7 0 2 8 11 3`|4|4|[4, 7, 8, 11] <br> [1, 7, 8, 11] <br> [1, 2, 8, 11] <br> [0, 2, 8, 11] | contoh dari PPT TG02 halaman 3|
|2|`5 4 3 2 1`|1|5|[5] <br> [4] <br> [3] <br> [2] <br> [1]| deret menurun (tidak ada yang naik)|
|3|`1 2 3 4 5 6 7 8 9 10`|10|-|[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]| input melebihi batas TREE_LIMIT (jumlah lis tidak didapatkan)|