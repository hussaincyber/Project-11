word = input("Enter the word you want to analyze: ")
char_to_find = input("Enter the single character you want to count: ").strip()
count = 0
for char in word:
    if char == char_to_find:
        # Increment the counter if a match is found
        count += 1

# --- 4. Output Result ---

print("\n--- Analysis Complete ---")
print(f"Word analyzed: '{word}'")
print(f"Target character: '{char_to_find}'")
print(f"Result: The character '{char_to_find}' appears {count} times in '{word}'.")