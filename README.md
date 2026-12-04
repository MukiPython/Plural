# Plural

A simple Python script that returns the plural form of a word.

Plural is a short Python program that returns the plural form of a given word, following the rules below.

## Rules

1. Words ending in `s`, `ss`, `ch`, `sh`, `x`, `z`, or `o` with a consonant before the final `o` form the plural by adding `es`.
2. Words whose last letter is `o` and whose second-to-last letter is a consonant form the plural by adding `s`.
3. Words whose last letter is `y` and whose second-to-last letter is a consonant form the plural by replacing the `y` with `i` and adding `es`.
4. Some words that end in `f` or `fe` replace the `f` with `v` and add `es`, or replace `fe` with `ves`, respectively.
5. All other words, except irregular ones, form the plural by adding `s`.

## How to run

1. Clone this repository, or copy and paste the script into a file on your machine:

   ```bash
   git clone https://github.com/MukiPython/Plural
   ```

   If this doesn't work, install the correct version of Git for your operating system.

2. Run the script with Python:

   ```bash
   cd Plural
   python plural.py
   ```

Made with ❤️ by Muhammad Ouedraogo (using Human Intelligence (HI) only)
