# Simple ELIZA Chatbot

โปรแกรมนี้เป็นแชตบอตแบบ Rule-Based ที่ได้รับแรงบันดาลใจจาก ELIZA พัฒนาด้วยภาษา Python โดยใช้ Regular Expression (Regex) ในการตรวจสอบรูปแบบข้อความของผู้ใช้ และเลือกตอบกลับตามกฎที่กำหนดไว้

## ความสามารถของโปรแกรม

- ตรวจสอบข้อความที่มีคำว่า `all`
- ตรวจสอบข้อความที่มีคำว่า `always`
- ตรวจจับประโยค `I'm sad` และ `I'm depressed`
- ตรวจจับข้อความในรูปแบบ `I'm ...`
- ตรวจจับข้อความที่มีคำว่า `my boyfriend`
- ตรวจจับข้อความที่มีคำว่า `my girlfriend`
- หากข้อความไม่ตรงกับเงื่อนไขใด โปรแกรมจะตอบกลับด้วย `PLEASE CONTINUE.`

## การติดตั้งและใช้งาน

```bash
git clone https://github.com/Sukritklayklee/ELIZA-6730300604.git
cd ELIZA-6730300604
python3 ELIZA.py
```

## ตัวอย่างการใช้งาน

### ตัวอย่างที่ 1

**Input**

```text
Men are all alike.
```

**Output**

```text
CAN YOU EXPLAIN WHAT YOU MEAN BY 'ALL'?
```

---

### ตัวอย่างที่ 2

**Input**

```text
They're always bugging us.
```

**Output**

```text
HAS IT REALLY HAPPENED EVERY SINGLE TIME?
```

---

### ตัวอย่างที่ 3

**Input**

```text
Well, my boyfriend made me come here.
```

**Output**

```text
TELL ME MORE ABOUT YOUR BOYFRIEND.
```

---

### ตัวอย่างที่ 4

**Input**

```text
Well, my girlfriend made me come here.
```

**Output**

```text
HOW IS YOUR RELATIONSHIP WITH YOUR GIRLFRIEND?
```

---

### ตัวอย่างที่ 5

**Input**

```text
I'm depressed.
```

**Output**

```text
I'M SORRY THAT YOU FEEL DEPRESSED.
```

---

### ตัวอย่างที่ 6

**Input**

```text
I'm sad.
```

**Output**

```text
I'M SORRY THAT YOU FEEL SAD.
```

---

### ตัวอย่างที่ 7

**Input**

```text
I'm happy.
```

**Output**

```text
WHAT MAKES YOU FEEL HAPPY?
```

---

### ตัวอย่างที่ 8

**Input**

```text
I'm tired.
```

**Output**

```text
WHAT MAKES YOU FEEL TIRED?
```

---

### ตัวอย่างที่ 9

**Input**

```text
Hello
```

**Output**

```text
PLEASE CONTINUE.
```

## การออกจากโปรแกรม

หากต้องการปิดโปรแกรม ให้พิมพ์

```text
q
```

แล้วกด Enter

## เทคโนโลยีที่ใช้

- Python 3
- Regular Expression (`re`)