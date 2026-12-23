tv_shows = ["friends", "parks and recreation","the office","30 rock","modern family"]

tv_show_cap = []

# Traditional way
for show in tv_shows:
    show_cap = show.title()
    tv_show_cap.append(show_cap)
    
print(f"Tv_show_cap → {tv_show_cap}") 

# How "30 rock" gets titled when first element is not letter → 

# When you use .title() on this string:"30 rock"
# It capitalizes the first letter of each word (separated by spaces)
# Numbers are ignored/left as-is
# So "30 rock" becomes "30 Rock"

# List Comprehension way
tv_show_cap= [show.title() for show in tv_shows]
print(f"Tv_show_cap → {tv_show_cap}")

# -------------------------------------------------------------------------------------
# Performing with conditional statement.{Q.Suppose user interest in TV-shows where more then 10 characters}

tv_shows_10_char = [show for show in tv_shows if len(show) >= 10]
print(f"Tv_show with lenght is more then 10 character → {tv_shows_10_char}")