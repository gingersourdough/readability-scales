import re
import pyperclip

# Input HTML with <div> and <br> tags
html = """
2<br>1<br>2<br>3<br>1<br>4<br>2<br>1<br>1<br>1<br>1<br>4<br>1<br>1<br>2<br>1<br>1<br>1<br>1<br>3<br>1<br>1<br>1<br>1<br>3<br>1<br>1<br>2<br>4<br>1<br>2<br>1<br>1<br>1<br>2<br>1<br>3<br>1<br>2<br>1<br>1<br>1<br>1<br>4<br>1<br>1<br>3<br>1<br>1<br>3<br>1<br>1<br>1<br>2<br>1<br>1<br>1<br>1<br>2<br>1<br>1<br>1<br>1<br>1<br>3<br>2<br>2<br>1<br>4<br>1<br>4<br>1<br>2<br>1<br>1<br>2<br>1<br>1<br>3<br>1<br>3<br>1<br>1<br>1<br>1<br>2<br>1<br>1<br>4<br>1<br>1<br>1<br>2<br>4<br>1<br>1<br>1<br>5<br>2<br>1<br>1<br>2<br>2<br>1<br>3<br>1<br>1<br>1<br>2<br>3<br>1<br>1<br>1<br>3<br>1<br>1<br>4<br>1<br>1<br>1<br>1<br>1<br>1<br>1<br>1<br>3<br>1<br>2<br>1<br>1<br>4<br>2<br>1<br>1<br>1<br>2<br>1<br>1<br>4<br>2<br>1<br>1<br>
"""
m = re.search(r'<div[^>]*id=["\']syl_result["\'][^>]*>(.*?)</div>',
              html, flags=re.DOTALL | re.IGNORECASE)
content = m.group(1) if m else html  
numbers = list(map(int, re.findall(r'\d+', content)))


total_count = len(numbers)
total_sum = sum(numbers)
count_ge3 = sum(1 for n in numbers if n >= 3)


pyperclip.copy(f"{total_count}\t{total_sum}\t{count_ge3}")

print("Words:", total_count)
print("Total Syllables:", total_sum)
print("Poly:", count_ge3)
print("Copied:", f"{total_count}\t{total_sum}\t{count_ge3}")
