#TXT Task #1
with open(r"C:\Users\sigit\OneDrive\Desktop\Tasks\tt_urls.txt", encoding="utf-8") as file:
    contents = file.readlines()

line=[]
main_url="https://www.random.com/lol/"

for i in range(len(contents)):
    if contents[i][-1] == "\n":
        line1=contents[i][0:-1].split("/")
    else:
        line1=contents[i].split("/")
    line.append(main_url+line1[-1])

deduplicated_lines=list(dict.fromkeys(line))

with open(r"C:\Users\sigit\OneDrive\Desktop\Tasks\tt_urls_cleaned.txt",'w', encoding="utf-8") as output:
    for row in deduplicated_lines:
        output.write(str(row) + '\n')