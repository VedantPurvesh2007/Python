The Registry Theory of Object-Oriented Programming

1. The Class (The Master Template & Registry)
A Class like `Car` acts as a **Manager Office** in memory.  
It contains three essential parts:
* **Name (Identity):** The "brand tag" (`"Car"`) that identifies this class.  
* **Structure (Blueprint):** The map of methods and attributes (no data yet — just slots).  
* **Registry (Address List):** Tracks every instance ever made from this class.

2. The Object (The Memory Key)
When you call `Car()`, you are requesting a **Copy**. 
* Python carves out a new block of RAM.
* It returns a **Unique Key** (the Memory Address).

3. The Reference Variable (The Label) 
The variable `obj` is the **Label** you stick onto that Key. 
* **Personalization:** It allows you to access that specific block of memory to add values.
* **Traceability:** Without this label, the "Garbage Collector" deletes the memory because it thinks you've lost the key.

4. The `isinstance(obj, Class)` Logic
This is a **Security Check** between a Label and a Registry.
* **Search:** It follows the Label to the Memory Address.
* **Match:** It asks the Class Registry: "Is this Address in your list of copies?"

- Component        - Your Discovery         - Technical Reality                         -
-                  -                        -                                           -
- **Class**        - Registry & Structure   - Method logic + `__subclasses__` tracking. -
- **Object**       - Memory Key (Copy)      - The Instance (allocated RAM).             -
- **Reference**    - The Label              - Pointer to the memory address.            -
- **`isinstance`** - Registry Lookup ,      - Validation of the object's lineage.       -