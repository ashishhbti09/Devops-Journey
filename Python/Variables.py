name = 'Ashish'
age = 39
education = "Masters"
print (name,age,education)

In Python, **datatypes** define the kind of values a variable can hold. Python is dynamically typed, so you don’t declare types explicitly—Python infers them from the value.  

---

## 🔑 Built‑in Data Types in Python

### 1. **Numeric Types**
- **int** → integers  
  ```python
  age = 25
  ```
- **float** → decimal numbers  
  ```python
  pi = 3.14159
  ```
- **complex** → complex numbers  
  ```python
  z = 2 + 3j
  ```

### 2. **Sequence Types**
- **str** → strings  
  ```python
  name = "Ashish"
  ```
- **list** → ordered, mutable collection   ### store multiple data types
  ```python
  fruits = ["apple", "banana", "cherry"]
  list constructor
  my_list = list((1,2,3,4,10.56,"Hello",True))
  print(my_list)
- **tuple** → ordered, immutable collection  
  ```python
  coords = (10, 20)
  ```

### 3. **Set Types**
- **set** → unordered, unique elements  
  ```python
  nums = {1, 2, 3}
  ```
- **frozenset** → immutable set  
  ```python
  frozen = frozenset([1, 2, 3])
  ```

### 4. **Mapping Type**
- **dict** → key‑value pairs  
  ```python
  student = {"name": "Ashish", "age": 25}
  ```

### 5. **Boolean Type**
- **bool** → True or False  
  ```python
  is_ready = True
  ```

### 6. **None Type**
- **None** → represents “no value” or null  
  ```python
  data = None
  ```

---

## 📦 Extra Notes
- Python also has **binary types** (`bytes`, `bytearray`, `memoryview`) for handling raw data.  
- You can check a variable’s type with:
  ```python
  type(x)
  ```

---

## ⚡ Quick Recap
- **Numbers** → int, float, complex  
- **Sequences** → str, list, tuple  
- **Sets** → set, frozenset  
- **Mapping** → dict  
- **Other** → bool, None, bytes  

