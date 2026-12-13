import sys; sys.path.insert(0, 'tools/content')
from lgen import *
from cutil import CF
L = 'cpp'
def X(s): return CF(s, 'cpp')

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('std::vector and std::array, adding and removing, at versus [], sorting with std::sort and lambdas, common algorithms, 2D vectors, and std::pair, std::tuple and structured bindings.',
   'std::vector dan std::array, menambah dan menghapus, at versus [], mengurutkan dengan std::sort dan lambda, algoritma umum, vector 2D, serta std::pair, std::tuple, dan structured binding.'),
  30, [
  M('''
  ## std::vector

  `std::vector<T>` is the default container: a growable array that manages its own memory. `push_back` (or `emplace_back`) appends, `pop_back` removes the last element, `insert` and `erase` work at any position (moving later elements), `size()` counts, and `front()`/`back()` read the ends. `std::array<T, N>` is the fixed-size version with no heap allocation.
  ''', '''
  ## std::vector

  `std::vector<T>` adalah container bawaan: array yang bisa bertambah dan mengelola memorinya sendiri. `push_back` (atau `emplace_back`) menambahkan di akhir, `pop_back` menghapus elemen terakhir, `insert` dan `erase` bekerja di posisi mana pun (menggeser elemen setelahnya), `size()` menghitung, dan `front()`/`back()` membaca kedua ujungnya. `std::array<T, N>` adalah versi berukuran tetap tanpa alokasi heap.
  '''),
  D('list-index'),
  R(X(r'''
  #include <array>
  #include <iostream>
  #include <string>
  #include <vector>

  void print(const std::vector<std::string>& v) {
      for (const auto& s : v) {
          std::cout << s << ' ';
      }
      std::cout << "(" << v.size() << ")\n";
  }

  int main() {
      std::vector<std::string> queue = {"Ana", "Budi", "Cici"};
      queue.push_back("Dedi");
      queue.insert(queue.begin(), "Eka");
      queue.erase(queue.begin() + 2); // removes "Budi"
      print(queue);
      queue.pop_back();
      std::cout << queue.front() << ' ' << queue.back() << ' ' << queue[1] << '\n';

      std::array<int, 7> week{}; // seven zeros
      week[2] = 5;
      std::cout << week.size() << ' ' << week[2] << '\n';

      std::vector<std::vector<int>> grid(3, std::vector<int>(4, 0));
      grid[1][2] = 7;
      for (const auto& row : grid) {
          for (int x : row) {
              std::cout << x;
          }
          std::cout << '\n';
      }
  }
  ''')),
  M('''
  `queue.begin() + 2` is an **iterator** pointing at index 2; containers and algorithms meet through iterators. `std::vector<int>(4, 0)` makes four zeros, and the outer constructor copies that row three times.

  ## Algorithms and lambdas

  `<algorithm>` has ready-made loops: `std::sort`, `std::find`, `std::count_if`, `std::max_element`, `std::reverse`, `std::unique`. C++20 adds **ranges** versions that take the whole container: `std::ranges::sort(v)`. A comparison or test is passed as a **lambda**, a small inline function such as `[](int a, int b) { return a > b; }`. `std::stable_sort` keeps equal elements in their order.
  ''', '''
  `queue.begin() + 2` adalah **iterator** yang menunjuk ke indeks 2; container dan algoritma bertemu lewat iterator. `std::vector<int>(4, 0)` membuat empat nol, dan konstruktor luar menyalin baris itu tiga kali.

  ## Algoritma dan lambda

  `<algorithm>` berisi loop siap pakai: `std::sort`, `std::find`, `std::count_if`, `std::max_element`, `std::reverse`, `std::unique`. C++20 menambahkan versi **ranges** yang menerima seluruh container: `std::ranges::sort(v)`. Pembanding atau pengujian dikirim sebagai **lambda**, fungsi kecil sebaris seperti `[](int a, int b) { return a > b; }`. `std::stable_sort` mempertahankan urutan elemen yang sama.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <iostream>
  #include <string>
  #include <vector>

  struct Product {
      std::string name;
      int price;
  };

  int main() {
      std::vector<int> nums = {10, 9, 1, 25, 9};
      std::ranges::sort(nums);
      auto last = std::unique(nums.begin(), nums.end()); // moves duplicates to the end
      nums.erase(last, nums.end());
      for (int n : nums) {
          std::cout << n << ' ';
      }
      std::cout << '\n';
      auto it = std::ranges::find(nums, 25);
      std::cout << "25 at index " << (it - nums.begin()) << ", max " << *std::ranges::max_element(nums)
                << ", evens " << std::ranges::count_if(nums, [](int n) { return n % 2 == 0; }) << '\n';

      std::vector<Product> products = {{"tea", 5000}, {"cake", 18000}, {"rice", 12000}, {"milk", 12000}};
      std::ranges::sort(products, [](const Product& a, const Product& b) {
          return a.price != b.price ? a.price > b.price : a.name < b.name;
      });
      for (const auto& p : products) {
          std::cout << p.name << ':' << p.price << ' ';
      }
      std::cout << '\n';
  }
  ''')),
  M('''
  `std::unique` only moves consecutive duplicates to the end and returns where they start; `erase` then removes them (the "erase-unique" idiom). The comparison lambda sorts by price descending and breaks ties by name.

  ## Pairs, tuples and structured bindings

  `std::pair<A, B>` holds two values (`.first`, `.second`) and `std::tuple` holds any number. **Structured bindings** `auto [name, age] = person;` unpack them, and also unpack struct fields and map entries. For data with meaning, a small `struct` with named fields reads better than `.first` and `std::get<2>`.
  ''', '''
  `std::unique` hanya memindahkan duplikat yang berurutan ke akhir dan mengembalikan tempat mereka dimulai; `erase` lalu menghapusnya (idiom "erase-unique"). Lambda pembanding mengurutkan berdasarkan harga menurun dan memutus seri dengan nama.

  ## Pair, tuple, dan structured binding

  `std::pair<A, B>` menyimpan dua nilai (`.first`, `.second`) dan `std::tuple` menyimpan berapa pun. **Structured binding** `auto [name, age] = person;` membongkarnya, dan juga membongkar field struct serta entri map. Untuk data yang punya makna, `struct` kecil dengan field bernama lebih mudah dibaca daripada `.first` dan `std::get<2>`.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>
  #include <tuple>
  #include <utility>
  #include <vector>

  std::pair<int, int> min_max(const std::vector<int>& v) {
      int lo = v[0], hi = v[0];
      for (int x : v) {
          lo = std::min(lo, x);
          hi = std::max(hi, x);
      }
      return {lo, hi};
  }

  int main() {
      std::pair<std::string, int> person{"Sari", 24};
      auto [name, age] = person;
      std::cout << name << ' ' << age << ' ' << person.first << '\n';

      auto [lo, hi] = min_max({7, 3, 9, 4});
      std::cout << lo << ' ' << hi << '\n';

      std::tuple<std::string, int, double> row{"tea", 2, 5000.0};
      std::cout << std::get<0>(row) << ' ' << std::get<1>(row) * std::get<2>(row) << '\n';

      std::vector<std::pair<std::string, int>> scores = {{"Ana", 80}, {"Budi", 95}};
      for (const auto& [who, score] : scores) {
          std::cout << who << '=' << score << ' ';
      }
      std::cout << '\n';
  }
  ''')),
], [
  Q(('What does `v.at(10)` do on a 3-element vector here?', 'Apa yang dilakukan `v.at(10)` pada vector berisi 3 elemen di sini?'),
    [('Returns 0', 'Mengembalikan 0'), ('Stops with an out_of_range message', 'Berhenti dengan pesan out_of_range'), ('Reads garbage', 'Membaca sampah')], 1,
    ('v[10] would be undefined behaviour.', 'v[10] akan menjadi undefined behaviour.')),
  Q(('Which container has a fixed size known at compile time?', 'Container mana yang ukurannya tetap dan diketahui saat kompilasi?'),
    [('`std::vector`', '`std::vector`'), ('`std::array`', '`std::array`'), ('`std::string`', '`std::string`')], 1,
    ('No heap allocation.', 'Tanpa alokasi heap.')),
  Q(('What is a lambda?', 'Apa itu lambda?'),
    [('A small inline function you can pass around', 'Fungsi kecil sebaris yang bisa dikirim ke mana-mana'), ('A loop', 'Sebuah loop'), ('A container', 'Sebuah container')], 0,
    ('Algorithms take lambdas as comparisons and tests.', 'Algoritma menerima lambda sebagai pembanding dan pengujian.')),
  Q(('What does `auto [a, b] = some_pair;` do?', 'Apa yang dilakukan `auto [a, b] = some_pair;`?'),
    [('Unpacks the pair into two variables', 'Membongkar pair menjadi dua variabel'), ('Creates an array', 'Membuat array'), ('Compares a and b', 'Membandingkan a dan b')], 0,
    ('Structured bindings.', 'Structured binding.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('std::map and std::unordered_map, operator[] versus find and contains, counting and grouping, iterating in order, std::set and std::unordered_set, and custom keys.',
   'std::map dan std::unordered_map, operator[] versus find dan contains, menghitung dan mengelompokkan, menelusuri secara berurutan, std::set dan std::unordered_set, serta kunci buatan sendiri.'),
  25, [
  M('''
  ## map and unordered_map

  `std::map<K, V>` keeps its keys **sorted** (a balanced tree, O(log n) lookups); `std::unordered_map<K, V>` is a **hash table** with no order and average O(1) lookups. Both offer `m[key]`, `insert`, `erase`, `find`, `contains` (C++20) and `size`. Careful: `m[key]` **inserts** a default value when the key is missing, so use `contains` or `find` just to look.
  ''', '''
  ## map dan unordered_map

  `std::map<K, V>` menjaga kuncinya tetap **terurut** (pohon seimbang, pencarian O(log n)); `std::unordered_map<K, V>` adalah **hash table** tanpa urutan dengan pencarian rata-rata O(1). Keduanya menawarkan `m[key]`, `insert`, `erase`, `find`, `contains` (C++20), dan `size`. Hati-hati: `m[key]` **menyisipkan** nilai bawaan ketika kuncinya tidak ada, jadi pakai `contains` atau `find` jika hanya ingin melihat.
  '''),
  D('hash-buckets'),
  R(X(r'''
  #include <iostream>
  #include <map>
  #include <string>
  #include <unordered_map>

  int main() {
      std::map<std::string, int> stock = {{"rice", 25}, {"salt", 4}};
      stock["coffee"] = 7;
      stock["salt"] -= 1;
      std::cout << std::boolalpha << stock.contains("tea") << ' ' << stock.size() << '\n';
      int tea = stock["tea"]; // inserts tea = 0!
      std::cout << tea << ' ' << stock.size() << '\n';
      if (auto it = stock.find("rice"); it != stock.end()) {
          std::cout << it->first << " has " << it->second << '\n';
      }
      stock.erase("tea");
      for (const auto& [item, qty] : stock) { // sorted by key
          std::cout << item << '=' << qty << ' ';
      }
      std::cout << '\n';

      std::unordered_map<std::string, int> prices = {{"tea", 5000}, {"cake", 18000}};
      std::cout << prices.at("cake") << ' ' << prices.count("milk") << '\n';
  }
  ''')),
  M('''
  `find` returns an iterator to the entry (`it->first` is the key, `it->second` the value) or `end()` when missing. `at` throws (here: stops) for a missing key instead of inserting.

  ## Counting and grouping

  Because `m[key]` creates a zero (or empty) value on first use, counting is `++counts[word]` and grouping is `groups[key].push_back(item)`. To show the top entries, copy the pairs into a vector and sort it.
  ''', '''
  `find` mengembalikan iterator ke entrinya (`it->first` adalah kunci, `it->second` nilainya) atau `end()` jika tidak ada. `at` melempar exception (di sini: berhenti) untuk kunci yang tidak ada alih-alih menyisipkan.

  ## Menghitung dan mengelompokkan

  Karena `m[key]` membuat nilai nol (atau kosong) pada pemakaian pertama, menghitung cukup `++counts[word]` dan mengelompokkan cukup `groups[key].push_back(item)`. Untuk menampilkan entri teratas, salin pasangannya ke vector lalu urutkan.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <iostream>
  #include <map>
  #include <sstream>
  #include <string>
  #include <vector>

  int main() {
      std::string text = "the cat and the hat and the bat";
      std::map<std::string, int> counts;
      std::map<char, std::vector<std::string>> by_letter;
      std::istringstream words(text);
      std::string w;
      while (words >> w) {
          ++counts[w];
          by_letter[w[0]].push_back(w);
      }
      for (const auto& [word, n] : counts) {
          std::cout << word << ':' << n << ' ';
      }
      std::cout << '\n';
      for (const auto& [letter, list] : by_letter) {
          std::cout << letter << '=' << list.size() << ' ';
      }
      std::cout << '\n';

      std::vector<std::pair<std::string, int>> top(counts.begin(), counts.end());
      std::ranges::stable_sort(top, [](const auto& a, const auto& b) { return a.second > b.second; });
      std::cout << top[0].first << ' ' << top[1].first << '\n';
  }
  ''')),
  M('''
  `stable_sort` keeps the map's alphabetical order among equal counts, so ties come out sorted by word.

  ## Sets and custom keys

  `std::set<T>` and `std::unordered_set<T>` store unique values; `insert` returns a pair whose `.second` is `false` if the value was already there. `<algorithm>` provides `std::set_intersection`, `std::set_union` and `std::set_difference` for sorted ranges. A `std::map` key needs `<` (C++20 can generate it with `operator<=>`); an `unordered_map` key needs `==` and a hash function.
  ''', '''
  `stable_sort` mempertahankan urutan abjad dari map di antara jumlah yang sama, sehingga nilai seri keluar terurut menurut kata.

  ## Set dan kunci buatan sendiri

  `std::set<T>` dan `std::unordered_set<T>` menyimpan nilai unik; `insert` mengembalikan pair yang `.second`-nya `false` jika nilainya sudah ada. `<algorithm>` menyediakan `std::set_intersection`, `std::set_union`, dan `std::set_difference` untuk rentang terurut. Kunci `std::map` butuh `<` (C++20 bisa membuatnya dengan `operator<=>`); kunci `unordered_map` butuh `==` dan fungsi hash.
  '''),
  R(X(r'''
  #include <algorithm>
  #include <iostream>
  #include <iterator>
  #include <map>
  #include <set>
  #include <string>
  #include <vector>

  struct Cell {
      int row, col;
      auto operator<=>(const Cell&) const = default; // gives <, ==, …
  };

  void show(const std::vector<std::string>& v) {
      for (const auto& s : v) {
          std::cout << s << ' ';
      }
      std::cout << "| ";
  }

  int main() {
      std::set<std::string> morning = {"Ana", "Budi", "Cici"};
      std::set<std::string> evening = {"Cici", "Dedi"};
      std::cout << std::boolalpha << morning.insert("Ana").second << ' ' << morning.contains("Budi") << '\n';

      std::vector<std::string> both, all, only_morning;
      std::ranges::set_intersection(morning, evening, std::back_inserter(both));
      std::ranges::set_union(morning, evening, std::back_inserter(all));
      std::ranges::set_difference(morning, evening, std::back_inserter(only_morning));
      show(both);
      show(all);
      show(only_morning);
      std::cout << '\n';

      std::map<Cell, char> board;
      board[{0, 0}] = 'X';
      board[{1, 1}] = 'O';
      std::cout << board[{1, 1}] << ' ' << board.contains({2, 2}) << ' ' << board.size() << '\n';
  }
  ''')),
], [
  Q(('Which map keeps its keys sorted?', 'Map mana yang menjaga kuncinya terurut?'),
    [('`std::map`', '`std::map`'), ('`std::unordered_map`', '`std::unordered_map`'), ('Both', 'Keduanya')], 0,
    ('unordered_map is a hash table.', 'unordered_map adalah hash table.')),
  Q(('What does `m["x"]` do when "x" is missing?', 'Apa yang dilakukan `m["x"]` ketika "x" tidak ada?'),
    [('Returns an error', 'Mengembalikan error'), ('Inserts "x" with a default value', 'Menyisipkan "x" dengan nilai bawaan'), ('Nothing', 'Tidak ada')], 1,
    ('Use contains or find to only look.', 'Pakai contains atau find untuk sekadar melihat.')),
  Q(('What does `set.insert(x).second` tell you?', 'Apa yang diberitahukan `set.insert(x).second`?'),
    [('Whether x was newly inserted', 'Apakah x baru saja disisipkan'), ('The size', 'Ukurannya'), ('x itself', 'x itu sendiri')], 0,
    ('false means it was already there.', 'false berarti sudah ada.')),
  Q(('What does a struct need to be a `std::map` key?', 'Apa yang dibutuhkan struct agar bisa menjadi kunci `std::map`?'),
    [('A `<` comparison, for example from `operator<=>`', 'Perbandingan `<`, misalnya dari `operator<=>`'), ('A hash', 'Sebuah hash'), ('Nothing', 'Tidak ada')], 0,
    ('unordered_map needs == and a hash instead.', 'unordered_map butuh == dan hash sebagai gantinya.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Classes with private data and public methods, constructors and member initialiser lists, const member functions, operator overloading, enum class, and destructors with RAII.',
   'Class dengan data privat dan method publik, konstruktor dan member initializer list, fungsi member const, operator overloading, enum class, serta destruktor dengan RAII.'),
  30, [
  M('''
  ## Classes

  A `class` bundles data (**members**) with the functions that work on it (**methods**). `private:` members can only be touched by the class's own methods, `public:` ones by everyone; `struct` is the same thing with public as the default. A **constructor** has the class's name and sets up a valid object, ideally with a **member initialiser list** (`: owner_(owner), balance_(0)`). Methods that only read are marked `const`, which lets them be called on `const` objects.
  ''', '''
  ## Class

  `class` membungkus data (**member**) dengan fungsi-fungsi yang bekerja padanya (**method**). Member `private:` hanya bisa disentuh method milik class itu sendiri, member `public:` oleh siapa saja; `struct` sama saja dengan public sebagai bawaannya. **Konstruktor** bernama sama dengan class-nya dan menyiapkan objek yang sah, idealnya dengan **member initializer list** (`: owner_(owner), balance_(0)`). Method yang hanya membaca ditandai `const`, sehingga bisa dipanggil pada objek `const`.
  '''),
  D('class-instances'),
  R(X(r'''
  #include <iostream>
  #include <optional>
  #include <string>

  class Account {
  public:
      explicit Account(std::string owner) : owner_(std::move(owner)) {}

      void deposit(long amount) {
          balance_ += amount;
      }

      std::optional<std::string> withdraw(long amount) {
          if (amount > balance_) {
              return "only " + std::to_string(balance_) + " available";
          }
          balance_ -= amount;
          return std::nullopt;
      }

      long balance() const {
          return balance_;
      }
      const std::string& owner() const {
          return owner_;
      }

  private:
      std::string owner_;
      long balance_ = 0;
  };

  int main() {
      Account nina("Nina");
      nina.deposit(75000);
      if (auto err = nina.withdraw(100000)) {
          std::cout << "error: " << *err << '\n';
      }
      nina.withdraw(25000);
      std::cout << nina.owner() << ": " << nina.balance() << '\n';
      // nina.balance_ = 1000000; // error: 'balance_' is a private member
      Account copy = nina; // copies every member
      copy.deposit(1);
      std::cout << nina.balance() << ' ' << copy.balance() << '\n';
  }
  ''')),
  M('''
  Keeping `balance_` private means the only way to change it is through `deposit` and `withdraw`, so the rules (no negative balance) cannot be bypassed. `explicit` stops the compiler from turning a plain string into an `Account` by accident. A trailing underscore is a common naming habit for private members.

  ## Operators and enum class

  Classes can define operators: `operator==`, `operator+`, and `operator<<` to print with `std::cout`. C++20's `operator<=>` with `= default` generates all six comparisons from the members in order. Use `enum class` for a fixed set of named states.
  ''', '''
  Menjaga `balance_` tetap privat berarti satu-satunya cara mengubahnya adalah lewat `deposit` dan `withdraw`, sehingga aturannya (tidak boleh saldo negatif) tidak bisa dilewati. `explicit` mencegah compiler mengubah string biasa menjadi `Account` secara tidak sengaja. Garis bawah di akhir nama adalah kebiasaan penamaan yang umum untuk member privat.

  ## Operator dan enum class

  Class bisa mendefinisikan operator: `operator==`, `operator+`, dan `operator<<` untuk mencetak dengan `std::cout`. `operator<=>` dari C++20 dengan `= default` membuat keenam perbandingan dari member-membernya secara berurutan. Pakai `enum class` untuk sekumpulan status bernama yang tetap.
  '''),
  R(X(r'''
  #include <compare>
  #include <iostream>

  class Money {
  public:
      constexpr explicit Money(long rupiah) : rupiah_(rupiah) {}
      Money operator+(Money other) const {
          return Money(rupiah_ + other.rupiah_);
      }
      auto operator<=>(const Money&) const = default;
      friend std::ostream& operator<<(std::ostream& out, Money m) {
          return out << "Rp" << m.rupiah_;
      }

  private:
      long rupiah_;
  };

  enum class Size { Small, Medium, Large };

  Money price(Size s) {
      switch (s) {
          case Size::Small: return Money(15000);
          case Size::Medium: return Money(20000);
          case Size::Large: return Money(26000);
      }
      return Money(0);
  }

  int main() {
      Money total = price(Size::Medium) + price(Size::Large);
      std::cout << total << '\n';
      std::cout << std::boolalpha << (price(Size::Small) < price(Size::Medium)) << ' ' << (total == Money(46000)) << '\n';
  }
  ''')),
  M('''
  `friend` lets the non-member `operator<<` read `rupiah_`. Because `Money` is its own type, you cannot pass a plain `long` where money is expected.

  ## Destructors and RAII

  A **destructor** `~ClassName()` runs automatically when an object goes out of scope, in reverse order of construction. C++ builds resource management on this: an object acquires a resource (memory, a file, a lock) in its constructor and releases it in its destructor. This pattern is called **RAII** (Resource Acquisition Is Initialisation), and it is why `std::string`, `std::vector` and `std::ofstream` clean up after themselves without any `free` or `close` calls.
  ''', '''
  `friend` membuat `operator<<` yang bukan member bisa membaca `rupiah_`. Karena `Money` adalah tipe tersendiri, kamu tidak bisa mengirim `long` biasa di tempat yang mengharapkan uang.

  ## Destruktor dan RAII

  **Destruktor** `~NamaClass()` berjalan otomatis ketika objek keluar dari cakupan, dalam urutan terbalik dari pembuatannya. C++ membangun pengelolaan sumber daya di atas hal ini: objek memperoleh sumber daya (memori, file, lock) di konstruktornya dan melepaskannya di destruktornya. Pola ini disebut **RAII** (Resource Acquisition Is Initialisation), dan itulah sebabnya `std::string`, `std::vector`, dan `std::ofstream` membersihkan dirinya sendiri tanpa pemanggilan `free` atau `close`.
  '''),
  R(X(r'''
  #include <iostream>
  #include <string>

  class Timer {
  public:
      explicit Timer(std::string name) : name_(std::move(name)) {
          std::cout << "start " << name_ << '\n';
      }
      ~Timer() {
          std::cout << "stop " << name_ << '\n';
      }

  private:
      std::string name_;
  };

  void work() {
      Timer t("work");
      std::cout << "  working\n";
      if (true) {
          Timer inner("inner step");
          std::cout << "  inner work\n";
      } // inner is destroyed here
      std::cout << "  returning\n";
  } // t is destroyed here, on every way out of the function

  int main() {
      Timer total("main");
      work();
      std::cout << "main ends\n";
  }
  ''')),
], [
  Q(('Who can access a `private` member?', 'Siapa yang bisa mengakses member `private`?'),
    [('Only the class\'s own methods (and friends)', 'Hanya method milik class itu (dan friend-nya)'), ('Everyone', 'Semua orang'), ('Only main', 'Hanya main')], 0,
    ('struct members are public by default.', 'Member struct publik secara bawaan.')),
  Q(('Why mark a method `const`?', 'Mengapa menandai method dengan `const`?'),
    [('It promises not to change the object and works on const objects', 'Ia berjanji tidak mengubah objek dan bisa dipakai pada objek const'), ('It is faster', 'Lebih cepat'), ('It makes it static', 'Menjadikannya static')], 0,
    ('Getters are usually const.', 'Getter biasanya const.')),
  Q(('What does `auto operator<=>(const T&) const = default;` give you?', 'Apa yang kamu dapat dari `auto operator<=>(const T&) const = default;`?'),
    [('All comparisons, member by member', 'Semua perbandingan, member demi member'), ('A copy constructor', 'Konstruktor salinan'), ('Printing', 'Pencetakan')], 0,
    ('C++20 spaceship operator.', 'Operator spaceship C++20.')),
  Q(('What is RAII?', 'Apa itu RAII?'),
    [('Acquiring a resource in a constructor and releasing it in the destructor', 'Memperoleh sumber daya di konstruktor dan melepaskannya di destruktor'), ('A sorting algorithm', 'Algoritma pengurutan'), ('A kind of pointer', 'Sejenis pointer')], 0,
    ('Cleanup happens on every way out of a scope.', 'Pembersihan terjadi di setiap jalan keluar dari cakupan.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Abstract base classes with pure virtual functions, override, storing different types behind one interface with unique_ptr, templates, concepts, and when to choose each.',
   'Abstract base class dengan fungsi virtual murni, override, menyimpan tipe berbeda di balik satu interface dengan unique_ptr, template, concept, dan kapan memilih masing-masing.'),
  30, [
  M('''
  ## Interfaces with virtual functions

  An **abstract base class** declares what its children must do with **pure virtual** functions (`virtual double area() const = 0;`). Each derived class implements them with `override`, which makes the compiler check that the signature really matches. Code that holds a reference or pointer to the base calls the right implementation at run time (**dynamic dispatch**). A base class used this way needs a `virtual` destructor so that deleting through a base pointer destroys the whole object.
  ''', '''
  ## Interface dengan fungsi virtual

  **Abstract base class** mendeklarasikan apa yang harus dilakukan anak-anaknya dengan fungsi **virtual murni** (`virtual double area() const = 0;`). Setiap class turunan mengimplementasikannya dengan `override`, yang membuat compiler memeriksa bahwa signature-nya benar-benar cocok. Kode yang memegang referensi atau pointer ke base memanggil implementasi yang tepat saat berjalan (**dynamic dispatch**). Base class yang dipakai seperti ini butuh destruktor `virtual` agar menghapus lewat pointer base menghancurkan seluruh objek.
  '''),
  R(X(r'''
  #include <format>
  #include <iostream>
  #include <memory>
  #include <numbers>
  #include <string>
  #include <vector>

  class Shape {
  public:
      virtual ~Shape() = default;
      virtual double area() const = 0;
      virtual std::string name() const = 0;
      std::string describe() const { // shared code built on the interface
          return std::format("{} with area {:.2f}", name(), area());
      }
  };

  class Circle : public Shape {
  public:
      explicit Circle(double r) : r_(r) {}
      double area() const override {
          return std::numbers::pi * r_ * r_;
      }
      std::string name() const override {
          return "circle";
      }

  private:
      double r_;
  };

  class Rect : public Shape {
  public:
      Rect(double w, double h) : w_(w), h_(h) {}
      double area() const override {
          return w_ * h_;
      }
      std::string name() const override {
          return "rect";
      }

  private:
      double w_, h_;
  };

  int main() {
      std::vector<std::unique_ptr<Shape>> shapes;
      shapes.push_back(std::make_unique<Circle>(1.0));
      shapes.push_back(std::make_unique<Rect>(2.0, 3.0));
      double total = 0;
      for (const auto& s : shapes) {
          std::cout << s->describe() << '\n';
          total += s->area();
      }
      std::cout << std::format("total {:.2f}\n", total);
  }
  ''')),
  M('''
  `std::unique_ptr<Shape>` owns each object and deletes it automatically (lesson 17); the vector can hold circles and rectangles side by side because it stores pointers to the base. `std::numbers::pi` comes from `<numbers>` (C++20).

  ## Templates

  A **template** writes code once for many types: `template <typename T> T largest(const std::vector<T>& v)`. The compiler generates a separate version for each type used, so there is no run-time cost. Class templates work the same way: `std::vector<T>` itself is one.
  ''', '''
  `std::unique_ptr<Shape>` memiliki setiap objek dan menghapusnya otomatis (pelajaran 17); vector-nya bisa menyimpan lingkaran dan persegi panjang berdampingan karena yang disimpan adalah pointer ke base. `std::numbers::pi` berasal dari `<numbers>` (C++20).

  ## Template

  **Template** menulis kode sekali untuk banyak tipe: `template <typename T> T largest(const std::vector<T>& v)`. Compiler membuat versi terpisah untuk setiap tipe yang dipakai, jadi tidak ada biaya saat berjalan. Template class bekerja dengan cara yang sama: `std::vector<T>` sendiri adalah salah satunya.
  '''),
  R(X(r'''
  #include <iostream>
  #include <optional>
  #include <string>
  #include <vector>

  template <typename T>
  std::optional<T> largest(const std::vector<T>& items) {
      if (items.empty()) {
          return std::nullopt;
      }
      T best = items[0];
      for (const T& item : items) {
          if (best < item) {
              best = item;
          }
      }
      return best;
  }

  template <typename T>
  class Stack {
  public:
      void push(T value) {
          items_.push_back(std::move(value));
      }
      std::optional<T> pop() {
          if (items_.empty()) {
              return std::nullopt;
          }
          T top = std::move(items_.back());
          items_.pop_back();
          return top;
      }
      std::size_t size() const {
          return items_.size();
      }

  private:
      std::vector<T> items_;
  };

  int main() {
      std::cout << *largest(std::vector<int>{3, 9, 4}) << ' ' << *largest(std::vector<std::string>{"kiwi", "apple"}) << ' '
                << largest(std::vector<double>{}).has_value() << '\n';
      Stack<std::string> s;
      s.push("a");
      s.push("b");
      std::cout << *s.pop() << ' ' << s.size() << ' ' << *s.pop() << ' ' << s.pop().has_value() << '\n';
  }
  ''')),
  M('''
  ## Concepts

  An unconstrained template accepts any type and fails with a long error deep inside when the type does not fit. A C++20 **concept** names the requirement up front: `template <std::totally_ordered T>` or your own `concept Priced = requires(const T& t) { { t.price() } -> std::convertible_to<long>; };`. The error then says which requirement failed. Concepts give templates the checked "interface" that virtual functions give classes, but resolved at compile time.

  Choose **virtual functions** when the set of types is open and you need to store mixed types together; choose **templates with concepts** when the type is known at compile time and you want zero overhead.
  ''', '''
  ## Concept

  Template tanpa batasan menerima tipe apa saja dan gagal dengan error panjang jauh di dalam ketika tipenya tidak cocok. **Concept** C++20 menamai persyaratannya sejak awal: `template <std::totally_ordered T>` atau milikmu sendiri `concept Priced = requires(const T& t) { { t.price() } -> std::convertible_to<long>; };`. Error-nya lalu menyebut persyaratan mana yang gagal. Concept memberi template "interface" yang diperiksa, seperti yang diberikan fungsi virtual kepada class, tetapi diputuskan saat kompilasi.

  Pilih **fungsi virtual** ketika kumpulan tipenya terbuka dan kamu perlu menyimpan tipe campuran bersama-sama; pilih **template dengan concept** ketika tipenya diketahui saat kompilasi dan kamu ingin tanpa overhead.
  '''),
  R(X(r'''
  #include <concepts>
  #include <iostream>
  #include <string>
  #include <vector>

  template <typename T>
  concept Priced = requires(const T& item) {
      { item.price() } -> std::convertible_to<long>;
  };

  struct Food {
      std::string name;
      long cost;
      long price() const {
          return cost;
      }
  };

  struct Ticket {
      int seats;
      long each;
      long price() const {
          return seats * each;
      }
  };

  template <Priced T>
  long total(const std::vector<T>& items) {
      long sum = 0;
      for (const auto& item : items) {
          sum += item.price();
      }
      return sum;
  }

  int main() {
      std::vector<Food> lunch = {{"nasi", 15000}, {"teh", 5000}};
      std::vector<Ticket> tickets = {{2, 250000}};
      std::cout << total(lunch) << ' ' << total(tickets) << '\n';
      std::cout << std::boolalpha << Priced<Food> << ' ' << Priced<std::string> << '\n';
      // total(std::vector<int>{1, 2}); // error: int does not satisfy Priced
  }
  ''')),
], [
  Q(('What does `= 0` after a virtual function declare?', 'Apa yang dideklarasikan `= 0` setelah fungsi virtual?'),
    [('A pure virtual function every child must implement', 'Fungsi virtual murni yang wajib diimplementasikan setiap anak'), ('A default value', 'Nilai bawaan'), ('A deleted function', 'Fungsi yang dihapus')], 0,
    ('The class becomes abstract.', 'Class-nya menjadi abstrak.')),
  Q(('Why write `override`?', 'Mengapa menulis `override`?'),
    [('The compiler checks it really overrides a base function', 'Compiler memeriksa bahwa ia benar-benar meng-override fungsi base'), ('It is required for speed', 'Diwajibkan demi kecepatan'), ('It makes the function private', 'Menjadikan fungsinya privat')], 0,
    ('A typo in the signature becomes an error.', 'Salah ketik di signature menjadi error.')),
  Q(('Why does a polymorphic base class need a virtual destructor?', 'Mengapa base class polimorfik butuh destruktor virtual?'),
    [('So deleting through a base pointer destroys the whole derived object', 'Agar menghapus lewat pointer base menghancurkan seluruh objek turunan'), ('Style', 'Gaya'), ('It does not', 'Tidak butuh')], 0,
    ('Otherwise only the base part is destroyed.', 'Jika tidak, hanya bagian base yang dihancurkan.')),
  Q(('What does a concept add to a template?', 'Apa yang ditambahkan concept pada template?'),
    [('Named requirements checked at compile time with clear errors', 'Persyaratan bernama yang diperiksa saat kompilasi dengan error yang jelas'), ('Run-time checks', 'Pemeriksaan saat berjalan'), ('Virtual dispatch', 'Dispatch virtual')], 0,
    ('Errors name the failed requirement.', 'Error menyebut persyaratan yang gagal.')),
])
