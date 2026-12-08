class sett:
    def __init__(self):
        self.data = set()

    def add(self, word):
        self.data.add(word)

    def remove(self, word):
        self.data.discard(word)

    def contains(self, word):
        return word in self.data


st = sett()
while True:
    try:
        line = input()
    except EOFError:
        break
    if not line:
        continue
    if line == '#':
        break
    op, word = line.split()
    if op == '+':
        st.add(word)
    elif op == '-':
        st.remove(word)
    else:
        if st.contains(word):
            print('YES')
        else:
            print('NO')
