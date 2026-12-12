---
title: Files, modules and gems
level: intermediate
minutes: 25
summary: Splitting code with require and require_relative, modules as namespaces, module functions, constants and ::, private helpers, and installing gems with Bundler.
---

## require and require_relative

`require_relative "money"` loads `money.rb` from the same folder as the current file, once; `require "json"` loads a library from Ruby's load path (the standard library or installed gems). Everything a file defines at the top level (classes, modules, methods) becomes available after it is loaded. A project usually keeps its code in `lib/` and its entry point in `bin/` or `main.rb`.

```ruby run
File.write("money.rb", <<~'RUBY')
  module Money
    def self.rupiah(amount) = "Rp" + amount.to_s.reverse.scan(/\d{1,3}/).join(".").reverse
  end
RUBY

require_relative "money"
p require_relative("money") # false: already loaded
puts Money.rupiah(1_250_000)
require "json"
puts JSON.generate({ shop: "Warung Sari" })
```
```output
false
Rp1.250.000
{"shop":"Warung Sari"}
```

The example writes `money.rb` first so that it can run on its own; in a project the file already sits next to `main.rb`.

## Modules as namespaces

A `module` groups classes, methods and constants under one name, so two libraries can both have a `Invoice` class: `Billing::Invoice` and `Shipping::Invoice`. `::` reaches inside a module. A module can also hold helper methods: `module_function` makes them callable as `Temperature.c_to_f`, and `private_class_method` hides helpers that are not part of the public interface.

```ruby run
module Billing
  VAT = 0.11

  class Invoice
    attr_reader :total
    def initialize(total) = @total = total
    def vat = (total * VAT).floor
  end
end

module Shipping
  class Invoice
    attr_reader :courier
    def initialize(courier) = @courier = courier
  end
end

module Temperature
  def self.c_to_f(c) = round1(c * 9.0 / 5 + 32)
  def self.f_to_c(f) = round1((f - 32) * 5.0 / 9)

  def self.round1(x) = x.round(1)
  private_class_method :round1
end

bill = Billing::Invoice.new(100_000)
puts "#{bill.class} #{bill.total} vat #{bill.vat}, #{Shipping::Invoice.new('JNE').courier}"
puts Billing::VAT, Temperature.c_to_f(36.6), Temperature.f_to_c(98.6)
Temperature.round1(2.345)
```
```output
Billing::Invoice 100000 vat 11000, JNE
0.11
97.9
37.0
main.rb:29:in '<main>': private method 'round1' called for module Temperature (NoMethodError)
```

## Gems and Bundler

Libraries are packaged as **gems** and published on rubygems.org. A project lists them in a `Gemfile`; `bundle install` installs them and writes the exact versions to `Gemfile.lock`, and `bundle exec ruby main.rb` (or `require "bundler/setup"`) runs with exactly those versions. Commit both files.

```ruby
# Gemfile
source "https://rubygems.org"

ruby "~> 3.4"
gem "httparty", "~> 0.22"

group :test do
  gem "rspec", "~> 3.13"
end
```

```text
$ bundle install
$ bundle exec ruby main.rb
$ bundle add dotenv        # adds the gem to the Gemfile and installs it
```

<!-- quiz -->
1. What is the difference between `require` and `require_relative`?
   - [x] require_relative resolves the path from the current file's folder
   - [ ] None
   - [ ] require loads every time
   > require searches the load path.
2. How do you reach `Invoice` inside the module `Billing`?
   - [x] `Billing::Invoice`
   - [ ] `Billing.Invoice`
   - [ ] `Billing/Invoice`
   > :: reaches constants inside modules.
3. Which file records the exact gem versions installed?
   - [x] Gemfile.lock
   - [ ] Gemfile
   - [ ] main.rb
   > Commit both.
4. What does `private_class_method :round1` do?
   - [x] Makes Temperature.round1 callable only from inside the module
   - [ ] Deletes it
   - [ ] Makes it faster
   > Calling it from outside raises NoMethodError.
<!-- /quiz -->
