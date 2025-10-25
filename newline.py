import pyperclip

text = """
Waking up after surgery and anesthesia depends on the kind of anesthesia we are giving, the length of the procedure, and the type of procedure you are having. Usually, most patients wake up soon after the surgery is finished if there were no complications. This means opening your eyes, opening your mouth, and moving your arms and legs around if asked, in the next ten-fifteen minutes after the anesthetics are discontinued. That being said, most people do not remember this happening, and they feel more awake in the recovery room. The more recent anesthetics we use are eliminated quickly by your body. After your surgery, it is of special interest to both the surgery and the anesthesia team to wake you up as soon as possible to ensure that your neurologic function is as your baseline. Is this information helpful to you? 
"""


output = "\n".join(text.split())


pyperclip.copy(output)
