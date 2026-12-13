import json, textwrap, hashlib
R = {}
def C(s): return textwrap.dedent(s).strip('\n')

R['hello'] = C('''
fun main() {
    println("hello what can we build now?")
}
''')
R['comment'] = C('''
// A line comment runs to the end of the line.

/* A block comment
   can span lines. */

/** Returns the area of a rectangle. */
fun area(w: Int, h: Int) = w * h

fun main() {
    println(area(2, 3))
}
''')
R['variable'] = C('''
fun main() {
    var count = 3
    count += 1
    val name = "Sari" // val cannot be reassigned
    val price: Double = 12_500.0
    println("$count $name $price")
}
''')
R['constant'] = C('''
const val MAX_USERS = 100
const val TAX_RATE = 0.11
val SHOPS = listOf("Bandung", "Medan") // read-only list

object Limits {
    const val MAX_ITEMS = 50
}

fun main() {
    println("$MAX_USERS $TAX_RATE $SHOPS ${Limits.MAX_ITEMS}")
}
''')
R['types'] = C('''
fun main() {
    val age: Int = 25
    val big: Long = 9_000_000_000
    val ratio: Double = 4.5
    val ok: Boolean = true
    val letter: Char = 'K'
    val name: String = "Sari"
    val nothing: String? = null // only nullable types may hold null
    println("$age $big $ratio $ok $letter $name $nothing")
}
''')
R['convert'] = C('''
fun main() {
    println("42".toInt() + 1)
    println("3.5".toDouble() * 2)
    println(99.toString() + "!")
    println(7.9.toInt())
    println(Math.round(7.9))
    println("4x".toIntOrNull()) // null instead of an exception
    println(65.toChar())
}
''')
R['arithmetic'] = C('''
fun main() {
    println("${7 + 2} ${7 - 2} ${7 * 2}")
    println("${7 / 2} ${7 % 2} ${7 / 2.0} ${-7 / 2} ${Math.floorDiv(-7, 2)}")
    println(Math.pow(2.0, 10.0))
    println(Int.MAX_VALUE + 1) // overflows silently
}
''')
R['logic'] = C('''
fun main() {
    val age = 20
    val member = false
    println(age >= 18 && !member)
    println(age < 13 || member)
    val name: String? = null
    println(name ?: "guest")
    println(name?.uppercase())
}
''')
R['format'] = C('''
fun main() {
    val name = "Sari"
    val score = 92.456
    println("%s scored %.1f".format(name, score))
    println("[%-6s] [%5d] [%03d]".format(name, 42, 7))
    println(name.padEnd(6, '.') + "|")
}
''')
R['string-ops'] = C('''
fun main() {
    val t = "  Hello, World  ".trim()
    println(t.uppercase())
    println(t.length)
    println("World" in t)
    println(t.replace("World", "Kotlin"))
    println(t.substring(0, 5))
    println(t.split(", ").joinToString("-"))
    println(t.indexOf('W'))
}
''')
R['read-line'] = C('''
fun main() {
    print("Your name: ")
    val name = readln()
    println("Hi, $name!")
}
''')
R['if'] = C('''
fun main() {
    val temp = 31
    if (temp > 30) {
        println("hot")
    } else if (temp > 20) {
        println("warm")
    } else {
        println("cool")
    }
    val label = if (temp > 30) "bring water" else "fine" // if is an expression
    println(label)
}
''')
R['match'] = C('''
fun describe(value: Any?): String = when (value) {
    0 -> "zero"
    is Int -> if (value < 0) "negative" else "positive"
    "" -> "empty text"
    is String -> "text $value"
    null -> "nothing"
    else -> "something else"
}

fun main() {
    for (v in listOf(0, -4, 9, "", "hi", null, 2.5)) println(describe(v))
}
''')
R['for-range'] = C('''
fun main() {
    for (i in 0 until 5) print("$i ")
    println()
    for (i in 10 downTo 1 step 3) print("$i ")
    println()
}
''')
R['for-each'] = C('''
fun main() {
    val fruits = listOf("apple", "mango", "salak")
    for (fruit in fruits) println(fruit)
    for ((i, fruit) in fruits.withIndex()) println("$i: $fruit")
}
''')
R['while'] = C('''
fun main() {
    var n = 3
    while (n > 0) {
        println(n)
        n--
    }
    println("liftoff")
}
''')
R['function'] = C('''
fun greet(name: String, greeting: String = "Hello") = "$greeting, $name!"

fun minMax(xs: List<Int>): Pair<Int, Int> = xs.min() to xs.max()

fun main() {
    println(greet("Sari"))
    println(greet("Budi", greeting = "Hi"))
    val (lo, hi) = minMax(listOf(3, 9, 4))
    println("$lo $hi")
}
''')
R['lambda'] = C('''
fun main() {
    val square = { x: Int -> x * x }
    val add: (Int, Int) -> Int = { a, b -> a + b }
    val factor = 3
    val times = { x: Int -> x * factor } // captures factor
    println("${square(5)} ${add(2, 3)} ${times(4)}")
    println(listOf(1, 2, 3).map(square))
}
''')
R['list'] = C('''
fun main() {
    val nums = mutableListOf(3, 1, 2)
    nums.add(5)
    nums.add(0, 9)
    println(nums)
    println("${nums.size} ${nums.first()} ${nums.last()} ${nums.getOrNull(9)}")
}
''')
R['list-ops'] = C('''
fun main() {
    val nums = mutableListOf(5, 3, 8, 1)
    println(nums.sorted())
    println(nums.sortedDescending())
    println("${3 in nums} ${nums.indexOf(8)}")
    nums.remove(3)
    println("${nums.take(2)} ${nums.sum()} ${nums.min()} ${nums.max()}")
}
''')
R['map'] = C('''
fun main() {
    val ages = mutableMapOf("Sari" to 21, "Budi" to 25)
    ages["Cici"] = 19
    ages["Sari"] = ages.getValue("Sari") + 1
    println("${ages["Sari"]} ${"Dedi" in ages} ${ages.getOrDefault("Dedi", -1)}")
    for ((name, age) in ages.toSortedMap()) println("$name $age")
}
''')
R['set'] = C('''
fun main() {
    val a = setOf(1, 2, 3, 3)
    val b = setOf(2, 3, 4)
    println("${a.size} ${2 in a}")
    println(a intersect b)
    println(a union b)
    println(a - b)
}
''')
R['class'] = C('''
class Account(val owner: String) {
    var balance = 0
        private set

    fun deposit(amount: Int) {
        balance += amount
    }

    override fun toString() = "$owner: $balance"
}

fun main() {
    val account = Account("Sari")
    account.deposit(100)
    println(account)
}
''')
R['interface'] = C('''
interface Shape {
    val name: String
    fun area(): Double
    fun describe() = "%s %.2f".format(name, area()) // default method
}

class Circle(private val r: Double) : Shape {
    override val name = "circle"
    override fun area() = Math.PI * r * r
}

class Square(private val side: Double) : Shape {
    override val name = "square"
    override fun area() = side * side
}

fun main() {
    val shapes: List<Shape> = listOf(Circle(1.0), Square(2.0))
    for (s in shapes) println(s.describe())
}
''')
R['generic'] = C('''
fun <T : Comparable<T>> largest(items: List<T>): T = items.reduce { a, b -> if (b > a) b else a }

data class Box<T>(val value: T)

fun main() {
    println(largest(listOf(3, 9, 4)))
    println(largest(listOf("pear", "apple")))
    println(Box("age"))
}
''')
R['error'] = C('''
fun main() {
    try {
        val n = "12x".toInt()
        println(n)
    } catch (e: NumberFormatException) {
        println("not a number: ${e.message}")
    } finally {
        println("always runs")
    }
}
''')
R['raise'] = C('''
class InsufficientFundsException(val balance: Int) : Exception("insufficient funds")

fun withdraw(balance: Int, amount: Int): Int {
    require(amount > 0) { "amount must be positive" }
    if (amount > balance) throw InsufficientFundsException(balance)
    return balance - amount
}

fun main() {
    try {
        withdraw(50, 80)
    } catch (e: InsufficientFundsException) {
        println("${e.message} (${e.balance})")
    }
}
''')
R['import'] = C('''
import kotlin.math.sqrt          // standard library
import java.time.LocalDate       // any Java library works too
// Gradle: implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:1.10.2")

object Util {
    fun shout(s: String) = s.uppercase() + "!"
}

fun main() {
    println(Util.shout("built"))
    println(sqrt(16.0))
    println(LocalDate.of(2026, 1, 31).plusDays(1))
}
''')
R['file'] = C('''
import java.io.File

fun main() {
    val file = File(System.getProperty("java.io.tmpdir"), "notes.txt")
    file.writeText("first\\n")
    file.appendText("second\\n")
    file.forEachLine { println("> $it") }
    file.bufferedWriter().use { it.write("only line\\n") } // closed after the block
    println(file.readLines().size)
}
''')
R['json'] = C('''
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import kotlinx.serialization.encodeToString

@Serializable
data class User(val name: String, val age: Int, val roles: List<String>)

fun main() {
    val json = Json.encodeToString(User("Sari", 21, listOf("admin")))
    println(json)
    val back = Json.decodeFromString<User>(json)
    println("${back.name} ${back.roles.size}")
}
''')
R['map-filter'] = C('''
fun main() {
    val nums = listOf(1, 2, 3, 4, 5, 6)
    println(nums.filter { it % 2 == 0 }.map { it * it })
    println(nums.sum())
    println(nums.reduce { a, b -> a * b })
    println(nums.partition { it % 2 == 1 })
    println(nums.asSequence().map { it * 10 }.take(2).toList())
}
''')
R['reference'] = C('''
fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a                 // the same list
    val c = a.toMutableList() // a shallow copy
    b[0] = 100
    println("$a $c")
    println("${a === b} ${a === c} ${a == c}")
}
''')
R['concurrent'] = C('''
import kotlinx.coroutines.*

fun main() = runBlocking {
    val jobs = listOf("a", "b").map { name ->
        async {
            delay(if (name == "a") 50L else 10L)
            "$name done"
        }
    }
    println(jobs.awaitAll()) // results keep the order of the list
}
''')
R['assert'] = C('''
fun add(a: Int, b: Int) = a + b

fun main() {
    check(add(2, 3) == 5) { "add is broken" }
    println("all checks pass")
    // kotlin.test: assertEquals(5, add(2, 3))
}
''')

order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
assert set(order) == set(R)
out = ['# Kotlin reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```kotlin', R[k], '```', '']
text = '\n'.join(out)
assert '—' not in text
open('content/kotlin/reference.md', 'w').write(text)
json.dump({k: [R[k], 'Sari\n'] for k in order}, open('/tmp/kt/refjobs.json', 'w'), separators=(',', ':'))
print('ok')
