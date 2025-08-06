max_chars = 140

print('*' * 30)
tweetContent = input("Please input your tweet\n")

if len(tweetContent) < max_chars:
    print(f'the {len(tweetContent)} tweet works')
else:
    print(f'This post length is {len(tweetContent)}, which is {len(tweetContent) - max_chars} chars longer than limit')
print('*' * 30)