# SHL 题目识别结果

---
## Question 1:
The current selected programming language is Java 11. We emphasize the submission of a fully working code over partially
correct but efficient code. Once submitted, you cannot review this problem again. You can use System.out.println() to
debug your code. The System.out.println() may not work in case of syntax/runtime error. The version of Java 11 being
used is 11.0.2.
Note: The main class name must be "Solution".
Stephen is doing an internship in a company for N days. Each day, he may choose an easy task or a difficult task. He may
also choose to perform no task at all. He chooses a difficult task on days when and only when he did not perform any
work the previous day. The amounts paid by the company for both the easy and difficult tasks can vary each day, but the
company always pays more for difficult tasks.
Write an algorithm to help Stephen earn the maximum salary.

*Input:*

The first line of the input consists of two space-separated integers: num and type, representing the number of days of
the internship (N) and types of tasks available for each day (M is always equal to 2, respectively).
The next N lines consist of M space-separated integers: easy and hard, representing the amount set to be paid for the
easy task and the difficult task on that day, respectively.

*Output:*

Print an integer representing the maximum salary that Stephen can earn.
Constraints:
1 ≤ num ≤ 10⁵
type = 2
2 ≤ hard ≤ 10⁴
1 ≤ easy < hard

**Example:**

*Input:*
4 2
1 2
4 10
20 21
2 23

*Output:*

33

*Explanation:*

To earn the maximum salary, select the difficult task (10) from the 2nd row and the difficult task (23) from the 4th
row. The maximum salary earned = 10 + 23 = 33.

---

## 双指针算法 快1年

> 来源: `双指针算法 快1年.jpg`

Question:
You are playing an online game. In the game. a list of N numbers is given.
The player has to arrange the numbers so that all the odd numbers of the list come after the even numbers.
Write an algorithm to arrange the given list such that all the odd numbers of the list come after the even numbers.

Input:
The first line of the input consists of an integer num, representing the size of the list (N). The second line of the
input
consists of N space-separated integers representing the values of the list.

Output:
Print N space-separated integers such that ail the odd numbers of the list come after the even numbers.

Note:
The relative order of odd numbers and the relative order of even numbers in me output should ...

---

## 哈希表（字典）算法 1个月

> 来源: `哈希表（字典）算法 1个月.jpg`

Question:
The manager of a supermarket wishes to hold an event at which he will distribute gift baskets to lucky
customers. Each gift basket contains a pair of products. Each basket contains different product pairs, but the overall
value of the baskets may be the same. There are N types of products and each product has a price. The gift baskets will
awarded to the customers that pick a product pair that has a difference in price equal to the given integer value K.
Write an algorithm to help the Manager find the total numbers of lucky customers who will win a gift basket.
Input The
first line of the input consists of an integer* representing the types of products(N). The second line consists of N
space- separated integers representing the price of the products. The last line consists of an integer- K_input,
representing the given value K.

Output:
Print an integer representing the total number of lucky customers who will win a
gift basket,

---

## 哈希集合（Hash Set）算法 半年

> 来源: `哈希集合（Hash Set）算法 半年.jpg`

Question:
The current selected programming language is Java. We emphasize the Submission Of a fully working code over
partially correct but efficient Code.: Once submitted, ypu cannot review this problem again. You can to debug your code.
The rn•ay not Work use Of syntax/runtime error. The yersion OfJDK,being use" 15 NOt&, maih must "Solution". you are
giveri two lis€ of)diffeeent jenith$ positive integers. Write an algorithm to count the number of Clementi; Fnat are not
common to eachlisc.
Input The first line Of the input Consists Of an integer • /istinputLsi2e, an Integer representing
the number of elements In the first list The second line consists of N space-separated integers tepr,esenting the first
list of positive integers. The third line consists of an integer- listlnputZsize, eseniihgt:he number of elements in the
Second list - The last line consists of M space-separated integers rep/e{énting the second list of positive integers.

Output:
Print a positive integer representing th common to boththe lists of integer» Example
Input: 1234+76910. 10
Outpgt.'f 12 Exblanation; i, ements that are not , The numbersthat:arenot common to both lists are 2i 3, 9, 10. 11. 12,
u, 18, 19, 20), So,theoutputis 12:

---

## 图论结合深度优先搜索（DFS）的算法 4年

> 来源: `图论结合深度优先搜索（DFS）的算法 4年 .jpg`

Question:
The current sei«ed programming language is Java 11 , We emphasize the submission Of a fully working code over
partially correct but efficient code. Once Wbmitted, you cannot review this problem again. You can use system.outpnntln
to debug your code. The system.out.println() may work in case of syntax/runtime error. The version Of Java 11 being used
is II .02. A Universryhasinvtted N alumni fora dinner. The dinner table has a circular shape. Each alumnus is assigned
an invitation IDfromOtoN-1. Each alumnus Ekesexacttyonefellow alumnus and will attend the dinner only if heishe can be
seated next t0Fhe person he/she likes. Write an algorithm to find the IDs Of the alumni in a lexicographical order so
that maximum number of alumni attend the dinner. If more than one such seating arrangement exists, then output the one
that is lexicographically smaller. first line of the input consists of an integer num. representing the number of
alumni (N), The second line consists of N space-separated integers, a/umnilaOl. alumni/C11]....... alumni/mq-l]
representing the ID of the person whom Che alumnus likes. Print *ace-separated integers representing the IDs of the
alumni Who will attend the dinner. One alumnus can be liked •by muitiple alumni. 1 nums IOS 4 2341

Output:
: 1234
Explanaoon•. The first alumnus the person whose IO is 2. The second alumnus the person whose iD is 3. The third alumnus
likes rhe person whose IO is 4, The fourth alumnus likes the person whose 1. A maximum of 4 alumni can be seated around
the table in the following manner; 1-2-3-4

---

## 基于优先级队列（堆）的模拟算法  5年

> 来源: `基于优先级队列（堆）的模拟算法  5年 .jpg`

Question:
The current selected programming language is Python. 'Vile emphasize the submission of a fully working code
over partially correct efficient code. Use of certain header files is restricted. Once submitted, you ca not review this
problem again. You can use nnt to debug your code. The printmay Inot 'or ' i ' in case of syntax/runtime error. The erS1
of Python being used is 2.7. Shortest Job First (SJF) is a system fo scheduling task requests. Each task request is
characten±ed b •i request time (i.e., the time at which the task is submitted to the system) Its duratio (i.e., the time
needed to complete the task). When the SJF -system completes a task, it selects the task with the smallest duration to
execute next. If multiple tasks have the same smallest duration, SJF selects the task with the earliest request time.
The waiting time for a task is the difference between the request time and the actual start time (i.e., the time that it
spends waiting for the system to execute it). You may assume that the tasks arrive in such frequency that the system
executes tasks constantly and is never idle. Given a list of request times and duration times, calculate the average
task waiting time when scheduled using the Shortest Job First (SJF) algorithm.
Input The first line of input consists of
a positive integer - req_size, representing the number of tasks (N). The second line consists of N space- separated
integers - req[1J req{2Ja.... reqfNj representing the request time of the tasks. The third line consists of -a positive
integer dur_size, representing the number of tasks The last line consists of M space-seperated

---

## 基于优先队列（堆）的模拟算法 半年

> 来源: `基于优先队列（堆）的模拟算法 半年.jpg`

Question:
The current selected programming language iSJava. We emphasize the submission Of afulty working code over
partiallycorrectbut effcjent code. once submitted, you cannot review this problem again. You can use
System.out.println() to debugyour Code, The System.outprjnffn() may notwork in case of syntax./runtjme error. The
version ot JDK being used is 1.8.
Note:
: The main class name mustbe "SOIution•• In an organization, N employees With
employee IDs from 1 to N, are working in different teamS. Each employee shares a bond of great understanding with
his/her fellow team members. Each employeeis assigned an integer X that represents the employees efficiency. The sum of
efficiencies of all the employees indicates the reputation of the organization. Edwin IS appointed manager of the
organization forQ days. Edwin, being short-tempered, fires one employee each day. Because the team members have a close
relationship, K colleagues of the fired employee resign in protest. (These K colleagues have the least efficiency of the
remaining team members,) Kevin iS the head of the database management system and has to update the reputation of the
organization at the end of each day. Write an algorithm to help him determine the reputation of the organization at the
end of each day for Q number of days.
Input The first One of the input consists of an integer - num representing the
number of employees in the efficiency list (num is always equal to given number ot employees The second line consists of
N space-separated integers - em, em, ....,..effN-1, representing the efficiency of the employees. The third
lineconsistsof an integer - numT, representing the number of employees with a team ID (numTis always equal to given
number of employees N). The fourth line consists of N space-separated integers - idEO, /dE1. .......idEN-t. representing
the team ID of the employees. The fifth line consists of two Space-separated integers - numDays and nurnE, representing
the number of days for which Edwin is manager of the organization (Q) and me number of elements in each Q lines (numE (
P) is always equal to 2). The last Q lines consist of P space-separated integers - idFire and numResign, representing
the ID of the employee that was fired each day and the number Of employeeswhc resign along with the fired employee
respectively. Print Q space-separated integers representing the reputation of the organization at the end of each day. -
Constraints - 1 -snumg 109 -109 em, —effN.1 109 IS dEO, MEI, nutnT 1 snumDays s. num —-TsidF]res num -O' numResignc
number of employeesinthe team on ethe current day
Note:
¯The iD ofåfired empioyeecannot bethe ID Ota person who has
aiready resigned( : Example Anput; 234S =-12112 22 32 20

Output:
: Explanation: There are two teams(lffs 1' and@'iI A The
initiat reputation of the organizaqori At the end of dayl,emplOyee3bfired, arid erripiOyee'4iesignÄÅerev/Sed repu 7(11
At the end ofday2,emplpyee2iSfireg . Th Dry ,ut.at' 's

---

## 基本的幂运算和取模运算算法 两年

> 来源: `基本的幂运算和取模运算算法 两年.jpg`

The current selected programming languag$ Java, We emphasiif' submission Of@fully working code over efficient code, Once
submitted review this problem again, You I/ System.öutvrjntit)0 to debug the Systemoutlprintiin() may not wok in Ot
syntäk/runtime error, The version of JbK being used is i.8.
Note:
: The main class name must bé "Solution e Bob has to
send a secret code S to his boss. He designs a method to encrypt the code using two key values N and M. The formula that
he uses to develop the encrypted code is shown below: *Mrite an algorithm to help Bob encrypt the
Input The input
consists of an integer secretCode, representing the secret code (S). The second line consists of an integer fitstKeys
representing the first key value (NV —•he third line consists of an integer secondKey, representing the second key
value (M),

Output:
Print an integer represenung the code encrypted by Bob, Constraints secretCodes 109 C) firstKey,
secondKeys Example
Input: 2 3 4

---

## 屏幕截图 2026-02-26 114017

> 来源: `屏幕截图 2026-02-26 114017.png`

Question:
The current selected programming language is Java, We emphasize the submission of a fully working code wer
partially correct but efficient code. Once submitted. you cannot review this problem again. You can use System,
outprint/Mto debug your code. The System_out.print/no may not work in case of syntax'runtime error. The version of JDK
being used is 1.8.
Note:
The main class name must be "Solutlon"_ You are given a list of integers and an integer K Write
an algorithm to find the number of elements in the list that are strictly less than K. The first line ofthe input
consists of an integer - element_size , representing the number of elements in the iist The second line consists of N
space-separated integers element{lj, elementIN]. the list of integers. The last line consists of an integer-
representing the integer to be cornpared Ou tput Print a positive integer representing the number of elements 'n the
list that are strictly less than num Constraints -IOS s nums 10 -109 element". 109 7 1745632 elernent[NJ S The mat are
less than S are 1.2.3.4_

---

## 屏幕截图 2026-02-26 114109

> 来源: `屏幕截图 2026-02-26 114109.png`

Question:
The current selected programming language is Swift. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use debug your code.
The print() may not work in case of syntax/runtime error. The version Of Swift being used is 4.0.3. You are given a list
of integers and an integer K Write an algorithm to find the number of elements in the list that are strictly less than K

Input The first line of the input consists of an integer - element_size , representing the number of elements in the
list The second line consists of N space-separated integers - element(1J element[N1, representing the list of integers.
The last line consists Of an integer- nurn, representing the integer to be compared (K). output Print a positive integer
representing the number of elements in the list that are strictly less than num. Constraints -109 < nums 109 -109
elemental, elementt21...„ 109 Example
Input: 7 1745632 5

Output:
: Explanation: The numbers that are less than 5 are So.
the output is 4. element(NI s

---

## 屏幕截图 2026-02-26 114517

> 来源: `屏幕截图 2026-02-26 114517.png`

ælected programming language is Java. We emphasize the subrnission of a fully working code over correct but efficient
code. Once submitted, you cannot review this problem again. You can use "tem.out.pr/ntln() to debug your code. The
System.out.println() may not work in case of syntax/runtirne error. The of JOK being used is 1.8. . The main class name
rnust be -Solution". You are given a list of N unique positive numbers ranging from O to (N •1). Write an algorithm to
replace the value of each number with its corresponding index value in the list. first line of the input consists of an
integer size. representing the size of the list (N). The next line consists of N space-separated integers. arrtl 1.„.
ardN-11 representing the grven list of numbers.

Output:
Print N space-separated integers representing the list obtained
by replacing the values of the numbers with their corresponding index values in the list. Constraints O size' IOS O '
IOS O s i size
Note:
Nl the numbers in the list are unique. Example
Input'. 4

Output:
'. E. planation: Before the change.
the elements of the list are: aMOl•3. ard21•O and After the change. the elements of the list are: and •O

---

## 屏幕截图 2026-02-26 114549

> 来源: `屏幕截图 2026-02-26 114549.png`

Question:
The current selected programming language is Java. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use System.
out-printlno to debug your code. The System. outprintln() may not work in case of syntaoruntime error. The version of
IDK being used is 1.8.
Note:
: lhe main class name must be •solutlon". Write an algorithm to find the number Of
occurrences of needle in a given positive number haystack
Input The first line of the input consists of an integer
needle representing a digit The second line consists of an integer haystack, representing the positive number.

Output:

Print an integer representing the number of occurrences of needle in haystack. Constraints O needles 9 O S haystacks
99999999 Example
Input: 2 123228

Output:
: 3 Explanation: needle 2 occurs 3 times in the haystack.

---

## 屏幕截图 2026-02-26 114709

> 来源: `屏幕截图 2026-02-26 114709.png`

Question:
The current selected programming language is Swift We emphasize the submission of a fully working code over
parti*y correct but efficient code Once submitted. you cannot review thi problem again. You can use print/' to debug
your code. The may not work in case of syntaoruntime error. The version of being used is 4.03 A virtual memory
management system in an operating system uses First4mFirstOut (FIFO) cache. When a requested memory page is not the
cache and the cache full. the page that has been in the cache for the longest '%ration IS removed to make room for the
requested page, If the cache is not fun, then the requested page can Simply be added to the cache. A given page should
occur once 'n the at most Given the maxünum size of the cache and an array of page requests. calculate the number of
cache misses. A cache mss occurs when a page is requested but is not found in the cache. Initialty, the cache is empty

Input The first line of the input consists of an posaive hteger• representing the total number ot pages The second line
contains N space-sepMated positive integers gvge_requests/fJ. page requests,W- representme the page requests for N
pages. The last line consists of an max__ represemitv the size or the cache print tnteger the number or cache misses.
Assume that the •ray contains pages nwnbered the •SO. A p-« i p.e_ •s requested before a page at i' 1.

---

## 屏幕截图 2026-02-26 114814

> 来源: `屏幕截图 2026-02-26 114814.png`

Questlon t t,at efficient code, Once submitted, vou rannot ;t of Integers of size N. Write an algorithm to sort the
first K elements the •1st in ascending order and the remaining (IISt(Kl to 1) elements ' - desc nd•nu "ne of the input
consists of an integer- inputList_size, representing the number of elemen, 'uæxt line consists of N space-separated
integers representing the elements of the nst. line consists of an integer- num, representing the number of elements to
be sorted

Output:
space-separated integers representing the sorted list. Constraints Example he arranged in increasing or
det anci the

---

## 屏幕截图 2026-02-26 114838

> 来源: `屏幕截图 2026-02-26 114838.png`

Question:
case syntay/runtime error. The version 1.8
Note:
: The main class name must be "Solution Emerson is very fond of
strings, and he keeps trying to reverse them. His mother gives him two binary strings and asks him to convert the binary
string strl into str2 by applying the following rules: Step 1 : Reverse any substring of length 2 (of strl) and get
strl ' ( strl strl' Step 2: Reverse any substring of length 3 (of strl') and get strl " ( strl' strl" ). Step 3: Reverse
any substring of length 4 (of strl and get strl "' ( strl" strl"' ) . Step 4, Step 5 and so on. Write an algorithm to
hel* Emerson convert the binary string strl into str2, in the minimum number of steps.
Input The first line of the input
consists of a binary string - strl. The second line consists of a binary string - str2.

Output:
Print an integer
representing the minimum number of steps required to convert into s(r2. If there is no such way of conversion, then
print ".1". Constraints N s 30; "here N the length of strings.
Note:
At any Step Emerson can reverse oniy

---

## 屏幕截图 2026-02-26 114859

> 来源: `屏幕截图 2026-02-26 114859.png`

Question:
The manager of a supermarket wishes to hold an event at which he will distribute gift baskets to lucky
customers. Each gift basket contains a pair of products. Each basket contains different product pairs, but the overall
value of the baskets may be the same. There are N types of products and each product has a price. The gift baskets will
awarded to the customers that pick a product pair that has a difference in price equal to the given integer value K.
Write an algorithm to help the Manager find the total numbers of lucky customers who will win a gift basket.
Input The
first line of the input consists of an integer- list_input_size , representing the types of products(N). The second line
consists of N space- separated integers - representing the price of the products. The last line consists of an integer-
K_input, representing the given value K.

Output:
Print an integer representing the total number of lucky customers who
will win a gift basket.

---

## 屏幕截图 2026-02-26 115209

> 来源: `屏幕截图 2026-02-26 115209.png`

Question:
The current selected programming language is Swift. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use printo to debug
your code. The printo may not work in case of syntax/runtime error. The version of Swift being used is 4.0.3. You are
given a list of integers and an integer K. Write an algorithm to find the number of elements in the list that are
strictly less than K
Input The first line of the input consists of an integer - element_size , representing the number
of elements in the list (N). The second line consists of N space-separated integers - element"]. elementm....„. element[
NJ, representing the list of integers. The last line consists of an integer- num. representing the integer to be
compared

Output:
Print a positive integer representing the number Of elements in the list that are stricty less than num.
Constraints -109 s nums 109 -109 elementI'J. elemenu........„ Example
Input; '745632

Output:
; Explanation: The numbers
that are less than S are 1.2.3.4 SO. the output is 4.

---

## 屏幕截图 2026-02-26 115337

> 来源: `屏幕截图 2026-02-26 115337.png`

The current selected programming language is Swift. We emphasize the submission of a fully working code over partially
correct but efficient code. Once submitted, you cannot review this problem again. You can use printo to debug your code.
rhe printo may not work in case of syntax/runtime error. The version of Swift being used is 4.03 A virtual memory
management system in an operating System uses First4n-First-Out (FIFO) cache. When a requested memory page is not in the
cache and the cache is full, the page that has been in the cache for the longest duration is removed to make room for
the requested page, If the cache is not full then the requested page can simply be added to the cache. A given page
should occur once in the cache at most Given the maximum size of the cache and an array of page requests. calculate the
number of cache misses. A cache miss occurs when a page rs requested but is not found in the cache. Initially. the cache
is empty
Input The first line Of the input consists of positive "'teger• representing the total number of pages The
second line contains N space-separated positive Integers - page_ requestslOI page_ requests' page_ requestS[N•
representing the page requests for N pages The last line co ns•sts of a n integer• the size of the cache. Print an
integer representmg the number Of cache misses. Assume that the array page_ requests contains *ses the range •SO. A at
index i in requested before a page at "tdex Example Explanation: sho

---

## 屏幕截图 2026-02-26 140924

> 来源: `屏幕截图 2026-02-26 140924.png`

Question:
110 FfifHMJava 11.0.20 You are given a list of integers and an integer K. Write an algorithm to find the number
of elements in the list that are strictly less than K.
Input The first line of the input consists ofan integer -
element_size , representing the number of elements inthe list (N). The second line consists of N space-separated
integers - element[ll element[NI representing the list Of integers. The last line consists of an integer: num,
representing the-integer be compared (K).

Output:
Print a positive integer representingthe number of elements in the list
that are strictly less than num. Constra ints -109 num' 109 -109 element[l], element[N1' IOS Example
Input: 7 1745632 5


Output:
: 4 Explanation: The numbers that are less than 5 are So. the output is 4.

---

## 屏幕截图 2026-02-26 141015

> 来源: `屏幕截图 2026-02-26 141015.png`

uestton 116 —e n, öJWßsy•stem.outprint/nßiitft6$o 11ÜR11.o.20 Mr. Woods, an electrician has made some faulty connections
of eight street lights in Timberland city. The connections are such that if the street lights adjacent to a particular
light are both ON (represented as 1 ) or are both OFF (represented as O), then that street light goes OFF the next
night. Otherwise, it remains ON the next night. The Nuo street lights atthe end of the road have only a single adjacent
street light, so the other adjacent light can be assumed to be always OFF. The state of the lights on a particular day
is considered for the next day and not for the same day. Due to this fault, the people of the ciy are facing difficulty
in driving on the road at night. So, they have filed a complaint about this to the Head of the Federal Highway
Administration, Based on this complaint the head has asked for the report of the state of street lights after M days.
Write an algorithmxo output the state ofthe street lights after the given M days.
Input The first line of input consists
Of an integer currentSrate_size, representing the number of street lights (N). The next line consists of N
space-separated integers - currentState, representing the current state of the street lights (i.e., either O or l). The
last line consists of an integer - days representing the num>er of deys (M).

Output:
Print eight space-separated integers
representing the state of the street lights after M days. Constraints 1 days' 106 Example
Input: 8 1110111 2

Output:
:
00000110 Explanation: Adjacent to the street light posi\ion Ouyre Street lights O (assumption) and I . SO on the next
day, it will be 1.

---

## 屏幕截图 2026-02-26 141556

> 来源: `屏幕截图 2026-02-26 141556.png`

es Ion C990 —PAM', GCC 54.0 Shortest Job First (SJF) is a system for scheduling task requests. Each task request is
characterized by its request time (i.e., the time at which the task is submitted to the system) and its duration (ie the
time needed to complete the task). When the SF system completes a task. it selects the task with the smallest duration
to execute next. If multiple tasks have the same smallest duration, SJF selects the task with the earliest request time.
The waiting time for a task is the difference between the request time and the actual start time (i.e the Orne that it
9ends waiting for the system to execute it). You may assume that the tasks arrive in saxh frequency that the system
executes tasks constantly and is never idle. a list of request times and duration times, calculate the average task
waiting time '*hen scheduled the Shortest Job First (SJF) algorithm. Tt•r first line Of irv,ut consists of a positive
integer N, representing the number of tasks. Ttr *cond line consists Of N space-separated integers - reg[ll regT2V reg[
NJ rep-esenting the reqLæst of the tasks. third line consists of N space-seperated integers - dud '1. dur[2J.m durfMJ
representing the of the tasks. Pnm a real number the average task waiting time. which is calculated using Sd'*duhng.
Pont the output upto two decimal places only. 100 request urnes and durauon umes ore sorted in ascending order ot
request Ome.

---

## 屏幕截图 2026-02-26 142323

> 来源: `屏幕截图 2026-02-26 142323.png`

Question:
11, —e n, tÆfi 11.0.20 You are given a list of integers and an integer K. Write an algorithm to find the number
of elements in the list that are strictly less than K.
Input The first line of the input consists ofan integer -
element_size , representing the number of elements in the list (N). The second line consists of N space-separated
integers - element[1J element[2m—, element[N], representing the list of integers. The last line consists of an integer-
theinteger be compared (K).

Output:
Print a positive integer representingthe number of elements in the list that are
strictly less than num Constraints -109 num' 103 -109 element[Tl, e/ement[21 Example
Input: 7 1745632 5

Output:
: 4
Explanation: element[Nj' 109 The numbers that are less than 5 are 1 So. the output is 4.

---

## 屏幕截图 2026-02-26 142443

> 来源: `屏幕截图 2026-02-26 142443.png`

110 IlhÉ*R11.o.20 Mr. Woods, an electrician hasmade some faulty connections of eight street lights in Timberland city.
The connections are such that if the street lights adjacent to a particular light are both ON (represented as 1 ) or are
both OFF (represented as O), then that street light goes OFF the next night. Otherwise, it remains ON the next night.
The nuo street lights atthe end of the road have only a single adjacent street light, so the other adjacent light can be
assumed to be always OFF. The state of the lights on a particular day is considered for the next day and not for the
same day. Due to this fault;the people of the city are facing difficulty in driving on the road at night. So, they have
filed a complaint about this to the Head of the Federal Highway Administration. Based on this complaint the head has
asked for the report of the state of street lights after M days. Write an algorithmxo output the state ofthe street
lights after the given M days.
Input -The first line of input consists Of an integer currentState_size, representing the
number Of street lights (N). The next line consists of N space-separated integers - current-State, representing the
current state of the street lights (i.e., either O or l). The last line consists of an integer - days representing the
num>er of deys (M).

Output:
Print eight space-separated integers representing the state of the street lights afteh M
days. Constraints 1 days' 106 Example
Input: 8 1110111 2

Output:
: 00000110 Expla nation: Adjacent to the street light
posi the next day, it will be 1. n Oare itreet lights O (assumption) and I . SO on

---

## 屏幕截图 2026-02-26 142507

> 来源: `屏幕截图 2026-02-26 142507.png`

GCC Shortest Job First (SJF) is a system for scheduling task requests. Each task request is charactenzed by its request
time (i.e., the time at which the task is submitted to the s•ßtem) and its duration (i.e9 the time needed to complete
the Wien the SJF system completes a task. it selects the task with the smallest duration to execute next. If multiple
tasks have the same smallest duration, SJF selects the task with the earliest request time. The time for a task is the
difference between the request time and the Etu.l start time (J.e., the Orne thæ R vends waiting for the system to
execute it). You may assume that the tasks arrive in such frequency that ttr system executes tasks constantly and is
never idle. a list of request times and duration times. calculate the average task waiting tirne *ten First (SJF)
algorithm. Ttæ first line irput consists of a positive integer N. representing the number of tasks. *cond consists of N
space-separated integers - req['l reqT2E representing the of the tasks. turd line of N space-seperated integers -
durf2J.m ±rfNJ representing the Pnm real rumber the average task waiting time. which is calculated using two deornal
places only. O S 100 100 'eques' .nd du.øuon times sorted ascending order of request ume.

---

## 屏幕截图 2026-02-26 142653

> 来源: `屏幕截图 2026-02-26 142653.png`

Question:
110 —g IlfÉ*R11.o.20 Charlie has a magic mirror that shows the right-rotated versions of a given word. To
generate different right rotations of a word, the word is written in a circle in a clockwise Order and read it starting
from any given character in a clockwise order until all the characters are covered. For example, in the word "sample",
if we Start with W, we get the right rotated word as "plesam-. Write an algorithm to output 1 if the wordl is a right
rotation of word20therwise output -1. The first line of the input consists of a string word', representing the first
word. The second line consists of a string word2, representing the second word. Print 1 if the wordl is a right rotation
of word2 otherwise print -1. Both wordl and word2 contain only lowercase letters between
Input: For the word if start
With get the right-rotated word as "plesarn•. There are such nght rotations of "sample", including the word. So. the
output iS t.

---

## 屏幕截图 2026-02-26 144008

> 来源: `屏幕截图 2026-02-26 144008.png`

Question:
You are given a list of integers and an integer K. Write an algorithm to find the number of elements in the
list that are strictly less than K.
Input The first line of the input consists of an integer K. The second line consists
of N space-separated integers. element(l], elemen ... , clement[N], representing the list of integers. The last line
consists of an integer n . n represents the integer to be compared ( K).

Output:
Print a positive integer representing
the number of elements in the list that are strictly less than n. Constraints • 105 < n < 109 • —109 element[l],
clement(2], . , element( N] 109 Example
Input: 7

---

## 屏幕截图 2026-02-26 144556

> 来源: `屏幕截图 2026-02-26 144556.png`

Question:
110 —g m Charlie has a magic mirror that shows the right-rotated versions of a given word. To generate
different right rotations of e word. the word is written in a Circle in a clockwise order and read it starting from any
given character in a clockwise order until all the characters are covered. For example' in the word "sample" , if we
start with 'A, we get the right rotated word as " plesam-. an elgorithin to output I if the word 1 is a right rotation
of word2 Otherwise output -1 . nput The first line of the input consists of a string Uordl, representing the first word.
The second line consists of@string word2, representing the second word.

Output:
Print if the wordl is a right rotation Of
Word? otherwise print -1 .
Note:
Both wordl and word2 contain Ohlynowercase letters benveen a-Z. Exam ple InpUt•. Sample
plesam

Output:
: Forthe word -sample". if we start With we get the right-rotated word as -plesam". There : are such right
rotations of-sample", including the original word. so. the output iS 1.

---

## 屏幕截图 2026-02-26 150755

> 来源: `屏幕截图 2026-02-26 150755.png`

Question:
The current selected programming language is Python3.12. We emphasize the submission of a fully working code
over partially correct but effcient code. Once submitted, you cannot review this problem again. You can use print to
debug your code. The print may not work in case of syntax/runtime error. The version of Python3.12 being used is 3.12.
Design a way to sort the list of positive integers in the descending order according to frequency of the elements. The
elements with higher frequency come before those with lower frequency. Elements with the same frequency come in the same
order as they appear in the given list. The first line of the input consists of an integer num, representing the number
ofelements The second line consists of N space-separated integers representing the elements the list. Print N
space-separated integers representing the elements ofthe list sorted according to the frequency of elements present in
the given list' Example
Input: 19 12233344555566678910 55553336662244178910

---

## 屏幕截图 2026-02-26 151640

> 来源: `屏幕截图 2026-02-26 151640.png`

Question:
system.out.pnr,tlniüftßø Arya is attempting to solve a math problem. In this problem. she is given a tree with
N nodes, indexed from 1 to N where the node is indexed as 1. Each node of the tree has a defined value. She wants to
trace a path from one leaf to another leaf in such way that will award her the maximum score for that path. The score of
a path is defined as the product of node values along
Input The first line of the input consists of an integer N,
representing the number of nodes in the tree. The second line consists N space-separated integers representing the value
of each node in the tree. The next N-1 lines consist of two space-separated integers - a and b, representing the indices
of the starting node and ending node of an edge of the tree.

Output:
Pri nt an integer representing the maximum possible
score. Constraints ISN'104 -103 values 103 ; w%ere value is the value ofa node Example
Input: 4 -1232 12 13 34 1(-1) 2(

2)
    313)

Output:
: -12 Explanation: There is only one route from leaf 2 to leaf 4, as there are only 2 leaves. : Score
Score * 3 - -6 -6*2 -12 So best possible answer is -12,

---

## 屏幕截图 2026-02-26 151844

> 来源: `屏幕截图 2026-02-26 151844.png`

Question:
110 —g system.out.print/n(JöJaEFEff-Æo YWgfiJava 11M*N11.O.20 Charlie has a magic mirror that shows the
right-rotated versions of a given word. To generate different right rotations of a word, the word is written in a circle
in a clockwise order and read it starting frorn any given character in a clockwise order until all the characters are
covered. For example, in the word -sample", if we start with 'P, we get the right rotated word as "plesam•. Write an
algorithm to output 1 if the wordl is a right rotation of word2 otherwise output -1.
Input The first line of the input
consists of a string word', representing the first word. The second line consists of a string word2, representing the
second word. print I if the wordl is a right rotation of word2 otherwise print -l. Both wordl and word2 contain only
lowercase letters between a-Z. Example
Input: For the word "sample", if we start with we get the right-rotated word as
•plesam•. There are six such right rotations of "sample", including the original word. So. the output is 1.

---

## 屏幕截图 2026-02-26 151959

> 来源: `屏幕截图 2026-02-26 151959.png`

110 system.out.pnnt/n(JäJiEöEfVHJ0 Ilhf*R11.o.20 Mr. Woods, an electrician hasmade some faulty connections of eight
street lights in Timberland ciy. The connections are such that if the Street lights adjacent to a particular light are
both ON (represented as 1 ) or are both OFF (represented as O), then that street light goes OFF the next night.
Otherwise, it remains ON the next night. The two street lights atthe end of the road have only a single adjacent street
light, so the other adjacent light can be assumed to be always OFF. The state of the lights on a particular day is
considered for the next day and not for the same day. Due to this fault. the people of the city are facing difficulty in
driving on the road at night. So. they have filed a complaint about this to the Head of the Federal Highway
Administration. Based on this complaint the head has asked for the report of the state of street lights after M days.
Write an algorithm .to output the state of the street lights after the given M days.
Input The first line of input
consists Of an integer currentState_size. representing the number of street lights The next line consi5t5 of N
space-separated integers - currenrState, representing the current state of the street lights (i.e., either O or l). The
last lihe consists of an integer - days, representing the number of days (M).

Output:
Print eight space-separated
infegers representing the state of the street lights after M days, Constraints 1 days' 106 Example
Input: 8 1110111 2


Output:
: 00000110 Explanation: Adjacent to the street light at position O are street lights O (assumption) and 1 . So on

---

## 屏幕截图 2026-02-26 152106

> 来源: `屏幕截图 2026-02-26 152106.png`

current selected is We the Subrrüssion or a code partially bui code. review You use to your pin.' rtuy rut wurk ot used
is 3.12. two Wrie awa.hm to court the or elerrents nd to list firsi line ot the of • krtgth' ard 18Vth2. regesenong the
of the (N) in second (ML respeai•æty. lir* consists ot N space-separaed integers reprEent*G the first list positive
third hoe emsiSts M sp&e-sepuated the o! posäi•ve integers. a the count o' that are not comma. to It 10 1 12345576910
1112134567181920 12 the iS 12.

---

## 屏幕截图 2026-02-26 152924

> 来源: `屏幕截图 2026-02-26 152924.png`

!uestion rnutH3tNJava Charlie has a magic mirror that shows the right-rotated versions of a given word. To generate
different right rotations of a word, the word is written in a circle in a clockwise order and read it starting from any
given character in a clockwise order until all the characters are covered. For example, in the word "sample". if we
start with 'A, we get the right rotated word as "p!esam". Write an algorithm to output 1 if the wordl is a right
rotation of word2 otherwise output -1.
Input The first line of the input consists of a string wordl, representing the
first word. The second line consists of a string word2, representing the second word.

Output:
Print 1 if the wordl is a
right rotation of word20therwise print-I.
Note:
Both wordl and word2 contain only lowercase letters between a-Z. Example

Input: sample plesam

Output:
: 1 For the word "sample", if we start with we get the right-rotated word as "plesam". There
are Explanation: Six such right rotations of "sample-. including the original word. so, the output iS 1 .

---

## 屏幕截图 2026-02-26 153224

> 来源: `屏幕截图 2026-02-26 153224.png`

Question:

11. —g Æ, *Rsystem.outprint/nNftES0 IIPÉ*N11.o.20 Charlie has a magic mirror that shows the right-rotated
    versions of a given word. To generate different right rotations of a word, the word is written in a circle in a
    clockwise order and read it starting from any given character in a clockwise order until all the characters are
    covered.
    For example. in the word "sample", if we start With we get the right rotated word as "plesam". Write an algorithm to
    output 1 if the wordl is a right rotation of word20therwise output -1.
    Input The first line of the input consists of a
    string wordl, representing the first word. The second line consists of a string word2, representing the second word.

Output:
Print 1 if the wordl is a right rotation of word2 otherwise print -1.
Note:
Both wordl and word2 contain only
lowercase letters between a-Z. Example
Input: sample plesam

Output:
:

---

## 屏幕截图 2026-02-26 153247

> 来源: `屏幕截图 2026-02-26 153247.png`

java. ne, Sptemout.print'nOIiRfti4. System.out.printlnOöJGETEftm, f"9EfiJDK 1.8 lohn misses his bus and has to walk all
his way from home to school. The distance between his school and home is D units. He starts his journey with an initial
energy of K units. His energy decreases by 1 unit for every unit Of distance walked. On way to school. there are N juice
stalls. Each stall has a specific amount of juice in liters. His energy increases by 1 unit for every liter of juice
consumes.
Note:
that in Order to keep him walking he should have non-zero energy. Write an algorithm to help John out the
minimum number Of juice stalls at which he should stop to successfully reach the school. In case he cant reach the
school. the output will be 1. first line of ttr input cmsists of an integer N. representing the number of juice Stalls.
second line cmsists of N space-separated integers - dist,. distN representing the distance Of the ith Stall from John's
home. third cmsists of N spaceseparated integers • lit,. lit* litN representing the liters of juice available at the ith
stall. The last litr cmsists of two space-separated integers • D and K representing the distance of the school from
John's home and hrs ntaal enero. respectively. an representing the rnir-,irnurn number of juice stans at Which JOhn
should stop to reach the school successfully. 1sNs104 KS IOS E V.a,nat.on• JOhn•s energy he can reach the first stan. At
this point. his W.th he can move a further 2 units ot distance to reach the second stan. energy is zero units. He can
get 2 units

---

## 屏幕截图 2026-02-26 154944

> 来源: `屏幕截图 2026-02-26 154944.png`

Question:

Input The first line of the input consists of an integer - N representing the total number of apples that Josh
wants to The second line consists of two space- separated positive integers MI and P' representing the number of apples
in a lot and the lot's price at shop respectively. The third line consists of two space- separated positive integers -
M2 and P2 representing the number of apples in a lot and the lots price at shop B, respectively.

Output:
Print a positive
integer representing the minimum price at which Josh can buy the apples. Constraints O s N.PI, P2
Note:
There will always
be at least one solution. There is only one lot size for a particular shop. There is an unlimited supply of apples for
both the shops. Example
Input: 19 310

Output:
: Josh five lots from tne tust shop and one lot trom the snop

---

## 屏幕截图 2026-02-26 155030

> 来源: `屏幕截图 2026-02-26 155030.png`

Question:
mecurrent •selected ogramming language is Mhon3.12, We emöbä'-ize the submission of a Tully nocking code
correct but Once Whitted you Cannot . this pr oblem assin; qn to debug 'Our code. .Tbe vint m" workin Of _ The •version
Of be": used is 3.12 are given a list or ntegers and üneget K Mite an awritru•n to Of in the 'Fist th.t Strictb• than K
The first Orie oi the or integer eknentUe. regeseaire the of elerr*nß in the list (Ni The second line int*ß e'enenz,rNI
the Est or integers. c0iBi*S an integer- the be gnpued Pruu are Stiictb• trun 109 •109 ekrneWtZ 109 7 1745632' 5
txpLan"'e nun-bers less than 5 are thg is 4.

---

## 屏幕截图 2026-02-26 155052

> 来源: `屏幕截图 2026-02-26 155052.png`

Question:
öJCÅf# System.out.print/n(' System.out.println() n JDK 1.8 In a city there are N houses. Noddy is looking for a
plot of 'and in the city on which to build his house. He wants to buy the largest plot of land that will allow him to
build the largest possible house. All the houses in the city lie in a straight line and all of them have a house number
and a second number indicating the position of the hous from the entry point in the city. Noddy wants to find the houses
between which he can build the largest possibl Write an algorithm to help Noddy find the house numbers between which he
can build his largest possible house. The first line of the input consists of two space-separated integers num and val.
representing the number of houses (N) and the value val (where val is always equal to two representing the house
number (Hi) and the position of houses for N houses). The next N lines consist Oftwo space-separated integers
representing the house umber (Hi) and the position Print two space-separated integers representing the house numbers in
ascending order between which the Constraints 2 s nums 1 s 100 No two houses have the same position In the case Of
multiple possibilities. print the one With the least distance
Input 19 20

---

## 屏幕截图 2026-02-26 155115

> 来源: `屏幕截图 2026-02-26 155115.png`

TN current Wetted programming language is Pytiwn3.12 We emphasize the submission of a fully working code over partially
•erect but effoent code Once submitted. cannot review this problem again. You can use pthc to debug ywr code The pnm not
work in case Of syntax,lruntime error. The version of Python3.12 beng used is 3.12 misses his bus and to walk an his wry
fron-t home to school. The distance his school nd home is D units. He nrts his journey with an initial enerv of K units.
Hrs •new decreases by 1 unit for every unk of distance walked. On his way to "hool. there are N juice stalls Each stall
has a soecift amount of juxe in Eters. His enery •ncreases by 1 unk for eery lite,• of ,iuice he consumes.
Note:
that in
order to keep him walking he should have ror--:ero enerv Wrte an algorithm to help Phn figure out minimum number of
juice at which he should stop to successfu'y reach the In case he cant reach the school the output be -1.
Input The
first line Of the input consists Of an integer N. representing the number of juice stalls. The second line consists of N
space-separated integers - distr. dist2.- the distance of it staa from Jordi The t,ird line consists of N
space-separated integers tit'. IitNrepresentins the liters ofjuir.e The Last consists of space-separated integers • D
and K represent." the distance of the em. initial energy. respectivey. Print an integer representing the minirnum number
of juice sags at which John stop to reach 1 s NSIOZ 1 ITO IOS

---

## 屏幕截图 2026-02-26 155140

> 来源: `屏幕截图 2026-02-26 155140.png`

current language is Mhon3.12 We emébasize the submission or a pattialry cc*rect but efficient code. Orke y-uu cannot
review thi•problerrr You can use print debugyotz me 'Yint not work iO case Of Syntax/ruritirrie error. The Ot —112 being
used is 3.12: A distal mad-ire bin&y data which Of or Os IS. A signal M. in the dats eitt*r or •appearing consecutivew
the data, but M be the or. O' the Design way to Ot the rn"num SWL firsi fir* Ot Lhe integer t#resenting the knBh bina•y
CütSiStS or a or kvh Ot md IS Preu lerVh Exam*' : 6 101000 101000. M 1 in 9

Output:
:

---

## 屏幕截图 2026-02-26 155205

> 来源: `屏幕截图 2026-02-26 155205.png`

the ent selecteå is We the submission or a code parti.ø•,• correct but code. Orr e you review tris problem You use pitu
to your pint rruy work case ot error. The version or —3.12 is a sot e. N with city 1 to N are N" The roal ot a tree Ot
each conrects A path is a roal a cunbiruion tno 'us a tou booth that a to' equal td the ot paths ot to the rruxhu•n toll
reverue is Write an 'O Felp the autruny rnaünum is be t'*n p" 'itie city The first ot cmsats or • N R the ot khe state
runbe next R Qs two ayf and cåy2. repre*rtir' a int«s on tm Or rue boats con«t sart* N' IOS ay2'W Ttrre is tm cikS. cay
to IO .12 23 (2.3) 2 and J 4.

---

## 屏幕截图 2026-02-26 155228

> 来源: `屏幕截图 2026-02-26 155228.png`

current is We the of a code but etr«ient iode Once you this You use to work Ot erra. Ot is a city .e N hm.*S. is to He
to bw the ot Ind alloa Firn to the An the cay a 'ne and a ha_.Se and a seccnd ot entry cay. to *fich can house. Mie to
rutb«'S rust ot ot ot vdue . vd is to (H) N next N "s or (H) Prim 2 nun s 106 52 37 19 20 515 - 15 4 5. a«erøir•

---

## 屏幕截图 2026-02-26 155252

> 来源: `屏幕截图 2026-02-26 155252.png`

Question:
The current selected programming language is C. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use debug your code.
The printf() may not work in case of syntax/runtime error. The version of GCC being used is 5.5.0. Design a way to sort
the list of positive integers in the descending order according to frequency of the elements. The elements with higher
frequency come before those with lower frequency. Elements with the same frequency come in the same order as they appear
in the given list.
Input The first line of the input consists of an integer num, representing the number of elements in
the list (N). The second line consists of N space-separated integers representing the elements in the list

Output:
Print
N space-separated integers representing the elements of the list sorted according to the frequency of elements present
in the given list. Example
Input: 19 12233344555566678910

Output:
: 55553336662244178910 Explanation: The element 5 has
highest frequency. The elements 3 and 6 have same frequencies. So, their original order has been maintained in the
output. Similarly the frequecies of rest of elements will be found and arranged. so, the output will be: 555533366622441
78910

---

## 屏幕截图 2026-02-26 155315

> 来源: `屏幕截图 2026-02-26 155315.png`

Question:
The current selected programming language is Python3.12. We emphasize the submission of a fully workng code
over partially correct but efficient code. Once submitted, you cannot review this problem again. You can use pant to
debug your code. The prtntmay not work in case of syntax/runtime error. The verston of Python3.12 being used iS 3.12.
The vowels in the English alphabet are: (a. e. i, o, u, A E. I. O. U). Write an algorithm to all vowels from a given
string.
Input The input consists of the given string.

Output:
Print a string after removing all the vowels from the given
string. Constraints The given string contains English alphabets only. Example
Input: Myna meiSAnthony Explanation: After
removing the vowels. the string iS Mynmsnthny.

---

## 屏幕截图 2026-02-26 160156

> 来源: `屏幕截图 2026-02-26 160156.png`

Write an algorithm to find the number of occurrences of needle in given positive number haystack
Input The first line of
the input consists of an integer needle, representing a digit. The second line consists of an integer haystack,
representihg the positive number,

Output:
Print an integer representing the number of occurrences of needle in haystack
Constraints O needle 9 O haystack 99999999 Example
Input: 2

---

## 屏幕截图 2026-02-26 160931

> 来源: `屏幕截图 2026-02-26 160931.png`

Question:
JavaScript(V8 Engine) You are given two lists of different lengths of positive integers. Write an algorithm to
count the number of elements that are not common to each list.
Input The first line of the input consists of two
space-separated integers - length 1 and length2. an integer representing the number of elements in the first list (N)
and the number of elements in the second list (M), respectively. The second line consists of N space-separated integers
representing the first list of positive integers. The third line consists of M space-separated integers representing the
second list of positive integers.

Output:
Print a positive integer representing the count of elements that are not common
to both the lists of integers. Example
Input: 11 10 112345576910 11 12 134567181920

Output:
: 12

---

## 屏幕截图 2026-02-26 160954

> 来源: `屏幕截图 2026-02-26 160954.png`

Question:
The current selected programming language is Python3.12. We emphasize the submisston of a fully working code
over partially correct but efficient code. Once submitted, you cannot review this problem again. You can use print to
debug your code. The pont may not work in case of syntax/runtime error. The version of Python3.12 being used is 3.12. A
transportatjon company has begun service in a new city. Their specialty is affordable fares. They have identified some
Pickup locations rn the crowded areas of the city. Servicing these locations will Yield them the most customers. To
maximize their profitability, they Wish to determcne the minimum number of straight-line routes that will connect all
the Pickup locations. Write an algorithm to calculate the minimum number of straight-line routes that woll co•ver au the
pickup locations.
Input The first line of the input consisz of an integer N representing the number of Pickup The next N
line of the input consists of two space-separated integers representing the x and y coordinates Of the Pickup locations.

Output:
Pnnt an integer representing the minimum number of straight-line routes that will cover all the Pickup locations.
Constraints O' N' 103 •103 x.y 103: vhere x.y are the coordinates of the Pickup locations.

---

## 广度优先搜索（BFS）算法  快5年

> 来源: `广度优先搜索（BFS）算法  快5年.jpg`

Question:
case of syntax/runtime error. The version of JDR 1.8
Note:
: The main class name must be "Solution " Emerson is
very fond of strings, and he keeps trying to reverse them. His mother gives him two binary strings and asks him to
convert the binary string strl into str2 by applying the following rules: Step 1: Reverse any substring of length 2 (of
strl) and get strl' ( strl != strl ' ). Step 2: Reverse any substring of length 3 (of strl and get strl " ( strl ' !=
strl " ). Step 3: Reverse any substring of length 4 (of strl ") and get strl "' ( strl " != strl "' ) • Step 4, Step 5
and so on. Write an algorithm to heh Emerson convert the binary string strl into str2, in the minimum number of steps.

Input The first line of the input consists of a binary string - strl. The second line consists of a binary string -
str2,

Output:
Print an integer representing the minirnurn nurnber of steps required to convert str/ into str2. If there
is no such way of conversion, then print Constraints 2 < N 30; where N is the length of the strings,
Note:
At any step
Emerson can reverse only

---

## 排序+间隔取值算法

> 来源: `排序+间隔取值算法.jpg`

Question:
lhe current selected programming language is Java 21. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use
system.out.printlnto debug your code. The system.out.print/n() may not work in case of syntax/runtime error. The version
of Java 21 being used is 21.0.4. An alternate sort of a list consists of alternate elements (starting from the first
position) of the given list atter sorting it in an ascending order. You are given a list of unsorted elements. Write an
algorithm to find the alternate sort of the given list.
Input The first line of the input consists of an integer size.
representing the size of the given list (N). The second line consists of N space-separated integers arro arri arr„
representing the elements of input list

Output:
Print spaceseparated integers representing the alternately sorted
elements of the given list Constraints O sizes 106 -106 sarrs106 Example
Input 8 351591026

Output:
: Explanatjon: After
sortjrib the list IS [1. 2. 3, 5. 5. 6. 9, 101. so. the alternate elements of the sorted list are [1.3.5, 9].

---

## 数值判断+遍历算法

> 来源: `数值判断+遍历算法.jpg`

A company iS planning a big sale at which they Will give their customers a special promotional discount. Each customer
that purchases a product from the company has a unique customerlD numbered from 0 to N-I. Andy. the marketing head ofthe
company, has selected bill amounts of the N customers for the promotional scheme. The discountwill be yven to the
customers whose bill amounts are perfect squares. The customers may use this discount on a future purchase. Write an
algorithm to help Andy find the number of customers tnat Will be given discounts.
Input The first line of the input
consists of an integer numOfCust representing the number of customers whose bills are selected for the promotional
discount (N), The second line consists of N space-separated integers- bilb representing the bill amounts of the N
customers selected for the promotional discount. Print an integer representing the number of customers that will be
given discounts. Constraints O s nurnOfCusts 106 Osbi14<106 O i < numOfCust Example
Input: 6 2577 5481 48 34 2

---

## 枚举算法 快5年

> 来源: `枚举算法 快5年.jpg`

Question:
constant speed of VI meters per step for N steps. Martin is standing at X2 meters away from his home. He
wonders how fast he must run at some constant speed ofV2 meters per step so as to maximize F, where F equals the number
of his father's footsteps that Martin will land on during his run. It is given that the first step that Martin will land
on, from his starting position, will have been landed on by his father.
Note:
that if more than one prospective velocity
results in the same number of maximum common steps, output the highest prospective velocity as V2. Write an algorithm to
help Martin calculate F and V2.
Input The first line of the input consists of an integer tatherPos, representing the
initial position of Martin's father (Xl). The second line cons•sts of an integer tnaronPos, reptesenung the posuuon ot
Mar on ot the veloqty Vt ( V n,

---

## 深度优先搜索（DFS）算法 当前项目组3年 1

> 来源: `深度优先搜索（DFS）算法 当前项目组3年 1.jpg`

Question:
The current selected programming language is Java. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted. you cannot review this problem agaff-'. You can use System. to
debug your code. The System. outprinrln() may not work in Case Of syntax/runtime error. The version of JDK being used is
1.8-
Note:
: The main class name must be "Solution" The city authorities conduct a study of the houses in a residential
area for a city planning scheme. The area [s depicted in an aerial view and divided into an N x M grad. If a grid celt
contains some part Of a house roof, then it is assigned the value 1; othemise. the represents a vacant plot and 15
assigned the value O. Clusters of adjacent grid cells with value 1 represent a smgle house, Diagonally placed grids mth
value 1 dc not represent a single house. The area of a house is the number of Is that it spans. Write an algorithm to
find the area of the largest house.
Input The first line of the input consists of two space-separated integers - roM and
colsrepresenting the number of rows (N) and the number of columns in the grid respectively. The next N lines consist of
M space-separated integers representing the grid.

Output:
print an integer representing the area the largest house.
Constraints The elements of the grid consist of Os and S only. Example
Input 00000 01100 00000 00110 00100

Output:
:
Explanation: The area of the biggest hoose is 3. So. the output is 3. 1 1 1 1

---

## 环检测及最长环寻找算法  4.5年

> 来源: `环检测及最长环寻找算法  4.5年.jpg`

SHU Question:
The curven: selected programming language is Java. "Ne - emphasize the submission of a 'fully 'Vtvorking
code over partiätiY correct but efficient Once submitted you -cannot review this problem again can tuse to debug your
code. the Systenxoutgytotlnd) may oct work iitl caseof error. The version of JDK ±ing used iS 1.8. NoteiThe rnain class
name must be •t'So/U'tia•rt ÅUniversity has invited N dinner, The - ±iscireular in shapeThe urf'åerSity has esch •an
in.'iitatjan, 'D to N. Each ajurnhus VikesexacÜy one fellow alumnus and Wili attend the dinner if hefshe can be seated
next that person; You are asked plan the seating arrangement- Write Bigotithrn find the nuenber Of alumni wt-sb ettend
the dinner, " Thejfisst line Of input of •Hifiteger v person/dzsize representing the number of alumni The second line
Consists space-separated integers representing the iO Of the pe/son the alumnus likes.

Output:
Pl'int an
integerfepresentinÉ±hZ maximumrtumber of aiumni can azteöd the dinner One alumnus can be åiked by more than One alumni;
Constraints 1 perscyiid_sizes 105 Example Outpun with iO

---

## 稳定的双指针算法  快1年

> 来源: `稳定的双指针算法  快1年.jpg`

Question:
The current selected prograrntning langllgge WO' emph•site the gubmiS5jon a full} correct but efficient Once
submitted. you cannot revvevv this prouem again. Vou i' System. to debug your tode. The System, may not work in case Of
syntäWtuntitne error The version of JOK being used is 1.8.
Note:
: The main Class name must be 'Solutione You are playing
an online in the garne a list 0fN* numbers is givenÄhe player has to, arrange the nun-bers so that all the Odd numbers
of the list come after the Write algorithm to arrange 'the given list such thät all the odd numbers of the list come
after the even ,nurnbers• _lnput The fi+st linecfthe input consists of an integer num - The second iine of the input
consists Of N space-separated -itqesersrepresenting the values of the iist. mint •N space-separated integers such that
all the odd numbersofthe liStcome after theeven •nurnberE The relative order of odd numbers and the relative order of
ee-•en numbers in the oa.gput shOudd be same as, given i inplß Example
Input: 109833312222111

Output:
; 1098122233321 11
Ü.planationc even number> are placed befOcea odd. inumbers.

---

## 简单的遍历求和算法 两年

> 来源: `简单的遍历求和算法 两年.jpg`

•te city bus stations are located at equal distances (unit distance) from each other along a straight road. Each station
has a unique station ID. The buses do not travel to all of the bus stations, The highway administration needs to
determine the total distance that the buses cover. Given the IDs of the bus stations that have a bus operating between
them, write an algorithm to help the administration find the distance covered by all the city buses.
Input The first
line of the input consists of two space- separated integers num and constM, representing the number of buses (N) and
constM is always 2 . Next N lines consist of constM space-separated integers - busStopo and busStop1 representing the
IDs of the bus stations that ihave a bus operating between them.

Output:
Print an integer representing the distance
covered by the buses. Constraints O nums 105 1 busStopo < busSt0P1 '106 Example
Input: 32 35

Output:
;' Expia

---

## 算法：树结构的深度优先搜索 、准备5年

> 来源: `算法：树结构的深度优先搜索 、准备5年.jpg`

Question:
The first line of the input consists of an integer - num. representing the number of nodes in the tree (N). The
second line consists N space-separated integers representing the value of each node in the tree. The third line consists
of two space-separated integers - numEdges and numNodes. representing the number of edges (E) and the number of nodes
forming an edge (where V = 2 always), respectively. The next E lines consist of two space-separated integers - start and
end, representing the indices of the starting node and ending node of an edge of the tree.

Output:
Print an integer
representing the maximum possible score. Constraints 1 nums 103 -103 s val s 103 ; where val is the value of a node
numEdges = num-1 numNodes = 2 Example
Input: 4 -1 232 32 12 13

Output:
: .12 Explanation: 2(2) 3(3) 4(2) There is only one
route from leaf 2 to leaf 4, as there are only 2 leaves. : Score = Score = -2 3 = .6 = .60--12 So best possible answer
is -12.

---

## 线性扫描算法 1个月

> 来源: `线性扫描算法 1个月.jpg`

Question:
In a town, the houses are marked with English letters. A town committee wants to renovate each house, Because
funds are limitedi, they decide to renovate only the houses marked with vowels. The committee head gives the list of
houses to the members and asks them to identify the houses that will not be renovated. Write an algorithm to help the
committee members find the list of houses that will not be renovated.
Input The input:consists of a string houses,
representing the sequence of house markings.

Output:
Print a string representing the list of houses that will not be
renovated. If no such house is found then donot print anything. Constraints All the house markings are English letters,

Note:
The vowels are A, E. I, O, U, a, e, o,

---

## 贪心算法 4.5年

> 来源: `贪心算法 4.5年.jpg`

Question:
code over partially correct Out efficient code. Once submitted, yowcannot review this You can use System.
out.print\n0 to debus your todeu Thé System. out.pkint/n() may not work incase of syntax/runtme error. The version ofJDK
being used 1.8.
Note:
: The main class name mustbé "Solution". Ethan is the leader of a team with N members-Hé has
assigned an error score to each member in 'his team based on the bugs that he hasfoundid that perticv{ar task Because
the error score has increased to a significantly large value hé Wants to the team members a chance improve their error
scores, thereby improving their reputation in the orgenizaoon. He introduceS new rule that whenever;a 'teaimnember
completes a, project successfully, the error score ofthät member decreases by a and the error score of Bffthédtherteam
members whose scores greater than zero decreasg by a count Q Write an ailgorithm to heip Ethan find the minimum number
of projects that the team ihiusg compifte: in order to make the erti?r score of all the team members zero. . Inputl
•members A #gqnd linecO i pace-separated initegers- errorScore, repr Oiird •line: consi? i compP, representing the
count 'AltembérÅvh project successfully decreases (P). representing the by 'linegcnSi Whose •erio terthan zero creases
iqduipug integer the mihiimum of projects that the rpus; gJrnpleté in Ch? error scorf the team members project need
theri Constraints othQda compP$ 120 [ o s errorScore•ß 109 The error score of any member can n r Example
Input: 641

---

## 遍历交换算法 1年

> 来源: `遍历交换算法 1年.jpg`

programming language is Java. We emphasize the submission of a fully working code over correct but effioent code. Once
submitted, you cannot review this problem again. You can use *stem outprintln() to debug your code. The
System.out.pnnt/n() may not work in case of syntax/runtirne error. The of JOK being used 1.8.
Note:
: The main class name
must be -Solution". are given a list of N unique positive numbers ranging from O to (N Write an algorithm to replace the
value of each number Mth its corresponding index value in the list. The first line of the input consists of an integer
size, representing the size of the list (N). The next line consists of N space-separated integers. arrfOl. ardN-11
representing the grven list of numbers.

Output:
Prim N space-separated integers representing the list obtained by
replacing the values of the numbers with their corresponding index values in the list. O size' IOS O ' 105 O size Nl the
numbers in the list are unique. Example
Input'. 4

Output:
: 2310 Opianaoon: Before the change. the elements of the list
are: ardl ard21•O and After the change, the elements Of the list are: ard01.2. and •O

---

## 遍历算法 半年

> 来源: `遍历算法 半年.jpg`

Question:
The current selected programming language is Java. We emphasize the submission of a fully working code over
partially correct but efficient code. Once submitted, you cannot review this problem again. You can use debug your code.
The System. outpnntln() may not work in case of syntax/runtime error. The version of IDK being used is 1.8.
Note:
: The
main class name must be •solution Write an algorithm to find the number of occurrences of needle in a given positive
number haystack
Input The first line of the input consists of an integer needle, representing a digit. The second line
consists of an integer haystack, representing the positive number. Print an integer representing the number of
occurrences of needle in haystack Constraints O s needle S 9 0 haystack s 99999999 Example
Input: 2 123228 '

Output:
: 3
Explanation: needle2 occurs 3 times in the haystack.

---

## 遍历计数算法 4.5年

> 来源: `遍历计数算法 4.5年.jpg`

Question:
The current selected programming language is Java. We emphaSize the submission of a fully working code over
pattially correct out efficient code. Once submitted,you cannot review thiS problem again: You can use System debus your
code. The Systemoutprjntin() may not work in: case of syntax/runtime error. Thé of JDK being used is 1.8
Note:
: The main
class name must be "Solution"] You are given a list ofintegersahd K Wfite an algorithm to find the numbek of elernents '
h the list that are strictly less than, K
Input - The first lihe of the input consists of an integer - Aement-Siz€i
representing the number of elements- the list The secondline consjsts bf N space-separated integers elementITj*, -
elementfNl, representing the integers. The last fine consists of anjntegeg•; nun •representing the integer to bé
compare4 001

Output:
Print a positive i representing the of elements in the list that are strictly less than num
Constraints -109 9 -109 elementINJk 109 Example input: 7 1745632, 4 Explanation: The numoers that are less than S are
So. tne output is 4.

---

