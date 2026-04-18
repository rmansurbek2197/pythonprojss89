class DiffTool:
    def __init__(self, file1, file2):
        self.file1 = file1
        self.file2 = file2

    def read_files(self):
        with open(self.file1, 'r') as f1, open(self.file2, 'r') as f2:
            return f1.readlines(), f2.readlines()

    def compare_files(self):
        lines1, lines2 = self.read_files()
        diff = []
        for i in range(max(len(lines1), len(lines2))):
            if i >= len(lines1):
                diff.append(f'+ {lines2[i]}')
            elif i >= len(lines2):
                diff.append(f'- {lines1[i]}')
            elif lines1[i] != lines2[i]:
                diff.append(f'- {lines1[i]}')
                diff.append(f'+ {lines2[i]}')
            else:
                diff.append(f'  {lines1[i]}')
        return diff

    def print_diff(self):
        diff = self.compare_files()
        for line in diff:
            print(line)

def main():
    tool = DiffTool('file1.txt', 'file2.txt')
    tool.print_diff()

main()