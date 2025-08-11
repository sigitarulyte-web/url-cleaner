A script that reads a list of URLs from a text file, cleans them, removes duplicates, and writes the results to a new file.

Steps:
1. Reads the URLs input file from `tt_urls.txt` line by line.
2. Strips newline characters and splits the URL by `/`.
3. Takes the last segment of each URL and appends it to a base URL.
4. Removes duplicates while preserving order.
5. Writes the cleaned list to a new file `tt_urls_cleaned.txt`.
