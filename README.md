A script that reads a list of URLs from a text file, cleans them, removes duplicates, and writes the results to a new file.

Steps:
- Reads URLs from `tt_urls.txt`
- Appends each unique last segment to a fixed base URL
- Removes duplicate entries while keeping the original order
- Saves cleaned URLs to `tt_urls_cleaned.txt`
