
import copy

classes = [["Math", [30, 35]], ["Science", [25, 28]]]

# Create deep copy
backup = copy.deepcopy(classes)

# Modify original student count
classes[0][1][0] = 50

print("Original Data:", classes)
print("Copied Data:", backup)
