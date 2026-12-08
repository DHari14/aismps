# AI: Search Methods For Problem Solving - Topic-Wise Questions

> Source PDF: `AI_Search_Methods_Topic_Wise_Questions.pdf`  
> Pages: 496

Image placements are marked inline as `![image qNNNN #k](../images/qNNNN/<file>.png)` — the path is relative to this Markdown file inside `extracted/`.

---

<!-- page 1 -->

AI: Search Methods For Problem Solving

Topic-Wise Question Bank (1298 unique questions from 39 papers)

Topics Overview

• 1. Uninformed State-Space Search (BFS, DFS, DFID) — 19 questions

• 2. Divide & Conquer / Memory-Bounded Search (DCBFHS, DCBSS, SMGS) — 1 questions

• 3. Informed & Heuristic Search (Best-First, A*, wA*) — 158 questions

• 4. Branch-and-Bound (Graph Search) — 51 questions

• 5. TSP via Branch-and-Bound — 177 questions

• 6. AND-OR Graphs & AO* Algorithm — 139 questions

• 7. Adversarial Search: Minimax & Alpha-Beta Pruning — 57 questions

• 8. Adversarial Search: SSS* Algorithm — 75 questions

• 9. CSP Modeling & Consistency — 35 questions

• 10. Waltz Algorithm & 2D Line-Drawing Labeling — 85 questions

• 11. Classical Planning (FSSP / BSSP & Multiarm Blocks World) — 111 questions

• 12. Goal Stack Planning (GSP) — 4 questions

• 13. GraphPlan (Planning Graphs) — 91 questions

• 14. Rule-Based Expert Systems: Rete Networks — 42 questions

• 15. Rule-Based Expert Systems: Conflict Resolution — 78 questions

• General / Other Search Concepts — 175 questions

<!-- page 2 -->

1. Uninformed State-Space Search (BFS, DFS, DFID) (19 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#4 (ID: 6406532280126)

Question 4 :
6406532280126
Total Mark : 1.00 | Type : SA
What will be the size of the OPEN list when GoalTest returns true during Breadth
First search? (Note: nodes already seen are not reopened.) Answers Case
Sensitive : Yes
Answer (Alphanumeric):
Answer
Accepted Answer : 1

[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#2 (ID: 6406532265724)

Question 2 : 6406532265724
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH A finite 2D plane of square shape has each side of length (D) exactly
equal to 100 trillion trillion trillion trillion lightyears rounded-down to the nearest
meter that is an EVEN NUMBER. Use unlimited-precision arithmetic for all
operations. The plane is covered end to end by a grid of unit squares each 1m x
1m. The grid (intersection points and unit sides) forms a graph (nodes and
undirected edges). Start node (S) is at the center of the plane. Goal node (G) is at
the north east corner of the plane. MoveGen(X) returns neighbours in
counterclockwise order [East, North, West, South]. Take h(X) as the square of the
Euclidean distance.
Answer the sub-questions based on the above problem using algorithms
presented in the lectures.

![image q0002 #1](../images/q0002/q0002_p002_01.png)


![image q0002 #2](../images/q0002/q0002_p002_02.png)


[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#4 (ID: 6406532265726)

Question 4 :
6406532265726
Total Mark : 1.00 | Type : SA
What will be the depth of the shallowest leaf node in the Breadth First search tree
when GoalTest returns true? Give a precise and concise answer. (Note: nodes
already seen are not reopened.) Answers Case Sensitive : No
Answer (Alphanumeric):
Answer

<!-- page 3 -->

Accepted Answer : D/2

[4] Source: 02_BUNDLE 44_paper_1.pdf | Q#2 (ID: 6406532126171)

Question 2 : 6406532126171
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH Consider a water-jug puzzle with three jugs a, b and c of capacities 5L,
3L and 2L, respectively. A state, encoded as a digit string ABC, denotes volume of
water in jugs a, b and c, respectively. For example, state 122 denotes that jugs a, b
and c contain 1L, 2L and 2L of water, respectively.
MoveGen takes a state ABC and returns a set of neighbours that are one move
away from ABC. For example, MoveGen(122) = { 032, 302, 320, 131 }. Based on the
above data, answer the given subquestions.

![image q0004 #1](../images/q0004/q0004_p003_01.png)


![image q0004 #2](../images/q0004/q0004_p003_02.png)


[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#3 (ID: 6406532126172)

Question 3 :
6406532126172
Total Mark : 1.00 | Type : SA
Let 212 be the start state and 131 be the goal state, find the shortest path from
start to goal. Enter the path starting with 212 as a comma separated list of states.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 212,230,500 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 212,410,401,131

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#4 (ID: 6406532126173)

Question 4 :
6406532126173
Total Mark : 1.00 | Type : SA
Let 212 be the start state and 131 be the goal state, find the sequence of moves

<!-- page 4 -->

that produce the shortest path from start to goal. Enter the sequence of moves as
a comma separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: aEb,aTc,bETa,cETb Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : cEa,bEc,aTb

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#6 (ID: 6406532126175)

Question 6 :
6406532126175
Total Mark : 1.00 | Type : MCQ
Under what cases does Depth First Iterative Deepening (DFID) guarantee to find
the shortest path if one exists?
OPTIONS :
When it inspects only new nodes.
When it inspects new as well as open nodes.
When it inspects new as well as closed nodes.
None of these

[8] Source: 02_BUNDLE 44_paper_2.pdf | Q#2 (ID: 6406532136625)

Question 2 : 6406532136625
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH Consider a water-jug puzzle with three jugs a, b and c of capacities 5L,
3L and 2L, respectively. A state, encoded as a digit string ABC, denotes volume of
water in jugs a, b and c, respectively. For example, state 212 denotes that jugs a, b
and c contain 2L, 1L and 2L of water, respectively.
MoveGen takes a state ABC and returns a set of neighbours that are one move
away from ABC. For example, MoveGen(212) = { 032, 302, 410, 230 }. Based on
the above data, answer the given subquestions.

![image q0008 #1](../images/q0008/q0008_p004_01.png)


![image q0008 #2](../images/q0008/q0008_p004_02.png)


<!-- page 5 -->

[9] Source: 02_BUNDLE 44_paper_2.pdf | Q#3 (ID: 6406532136626)

Question 3 :
6406532136626
Total Mark : 1.00 | Type : SA
Let 320 be the start state and 401 be the goal state, find the shortest path from
start to goal. Enter the path starting with 320 as a comma separated list of
states. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 320,302,500 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 320,122,131,401

[10] Source: 02_BUNDLE 44_paper_2.pdf | Q#4 (ID: 6406532136627)

Question 4 :
6406532136627
Total Mark : 1.00 | Type : SA
Let 320 be the start state and 401 be the goal state, find the sequence of moves
that produce the shortest path from start to goal. Enter the sequence of moves as
a comma separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: aEb,aTc,bETa,cETb Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : aTc,cTb,bEa

[11] Source: 02_BUNDLE 44_paper_2.pdf | Q#6 (ID: 6406532136629)

Question 6 :
6406532136629
Total Mark : 1.00 | Type : MCQ
Which of the following variants of Depth First Iterative Deepening (DFID) is
guaranteed to find the shortest path if one exists?
OPTIONS :
DFID that inspects only new nodes.
DFID that inspects new as well as open nodes.
DFID that inspects new as well as closed nodes.
None of these.

[12] Source: 03_BUNDLE 45_paper_1.pdf | Q#6 (ID: 6406531859403)

Question 6 :
6406531859403
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :

[13] Source: 04_BUNDLE 32_paper_1.pdf | Q#7 (ID: 6406531433663)

Question 7 :
6406531433663
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :

[14] Source: 04_BUNDLE 32_paper_2.pdf | Q#7 (ID: 6406531433236)

Question 7 :
6406531433236
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?

<!-- page 6 -->

OPTIONS :

[15] Source: 04_BUNDLE 32_paper_3.pdf | Q#7 (ID: 6406531424230)

Question 7 : 6406531424230
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :

[16] Source: 04_BUNDLE 32_paper_4.pdf | Q#7 (ID: 6406531423367)

Question 7 :
6406531423367
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :

[17] Source: 10_BUNDLE 11_paper_1.pdf | Q#3 (ID: 640653614390)

Question 3 :
640653614390
Total Mark : 1.00 | Type : SA
What is the path found by the Depth First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,E,G

[18] Source: 10_BUNDLE 11_paper_2.pdf | Q#3 (ID: 640653614020)

Question 3 : 640653614020
Total Mark : 1.00 | Type : SA
What is the path found by the Depth First Search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,E,G

<!-- page 7 -->

![image q0018 #1](../images/q0018/q0018_p007_01.png)


[19] Source: 11_BUNDLE 22_paper_1.pdf | Q#2 (ID: 640653565029)

Question 2 : 640653565029
Total Mark : 1.00 | Type : SA
SEARCH
A MoveGen for a state space where S is the start node and G is the goal node is
shown in the table. The MoveGen function returns nodes in the order as shown in
the table. Use DFS and BFS to find a path from S to G. Note: DFS and BFS inspect
only new nodes.
SEARCH
A MoveGen for a state space where S is the start node and G is the goal node is
shown in the table. The MoveGen function returns nodes in the order as shown in
the table. Use DFS and BFS to find a path from S to G. Note: DFS and BFS inspect
only new nodes. What is the path found by DFS? Enter the path as a comma
separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,G

![image q0019 #1](../images/q0019/q0019_p007_01.png)


<!-- page 8: no text or images -->

<!-- page 9 -->

2. Divide & Conquer / Memory-Bounded Search (DCBFHS, DCBSS, SMGS)

(1 Questions)

[1] Source: 01_BUNDLE 54_paper_2.pdf | Q#7 (ID: 6406532265729)

Question 7 :
6406532265729
Total Mark : 1.00 | Type : SA
What is the full form of DCBSS? Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : Divide and Conquer Beam Stack Search

<!-- page 10 -->

3. Informed & Heuristic Search (Best-First, A*, wA*) (158 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#5 (ID: 6406532280127)

Question 5 :
6406532280127
Total Mark : 1.00 | Type : SA
What will be the cost of the path found by the A* algorithm? Use Big-O notation.
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 0(1)

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#6 (ID: 6406532280128)

Question 6 :
6406532280128
Total Mark : 1.00 | Type : MCQ
The heuristic is __________ .
OPTIONS :
admissible
inadmissible

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#7 (ID: 6406532280129)

Question 7 :
6406532280129
Total Mark : 1.00 | Type : SA
What is the full form of DC BFHS? Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : Divide and Conquer Breadth First Heuristic Search

[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#5 (ID: 6406532265727)

Question 5 :
6406532265727
Total Mark : 1.00 | Type : SA

What will be the cost of the path found by the A* algorithm? Use Big-O notation.
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : O(e^D)

[5] Source: 01_BUNDLE 54_paper_2.pdf | Q#6 (ID: 6406532265728)

Question 6 :
6406532265728
Total Mark : 1.00 | Type : MCQ
The heuristic is __________ .
OPTIONS :
admissible
inadmissible

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#7 (ID: 6406532126176)

Question 7 :
6406532126176
Total Mark : 1.00 | Type : MSQ

<!-- page 11 -->

Given a finite state space with unit edge costs, and a heuristic function whose
properties are not known, which of the following algorithms are suitable for
finding the optimal path?
OPTIONS :
Depth First Search
Breadth First Search
Dijkstra's algorithm

Branch and Bound Search
A*
WA* for some w
Sparse Memory Graph Search (SMGS)

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#8 (ID: 6406532126177)

Question 8 :
6406532126177
Total Mark : 1.00 | Type : MSQ
If w is set to a large value (tending to infinity) then wA* algorithm will __________
.
OPTIONS :
behave like Best-First Search
behave like Dijkstra's algorithm
guarantee an optimal path if h is admissible
not guarantee an optimal path even if h is admissible

[8] Source: 02_BUNDLE 44_paper_1.pdf | Q#20 (ID: 6406532126189)

Question 20 :
6406532126189
Total Mark : 1.00 | Type : MCQ
What can you conclude about the given AND-OR decomposition?
OPTIONS :
The heuristic is admissible.
The heuristic is inadmissible.
The heuristic is sometimes admissible and sometimes inadmissible.

[9] Source: 02_BUNDLE 44_paper_1.pdf | Q#41 (ID: 6406532126210)

Question 41 :
6406532126210
Total Mark : 1.00 | Type : MCQ
If the given CSP is not already arc-consistent, then make it arc-consistent, and
then check if the resulting network is path consistent.
OPTIONS :
It is path consistent.
It is not path consistent.
Path consistency does not apply because the constraint graph has a cycle.

[10] Source: 02_BUNDLE 44_paper_2.pdf | Q#7 (ID: 6406532136630)

Question 7 :
6406532136630
Total Mark : 1.00 | Type : MSQ
Given a finite state space with edge costs that may or may not be Euclidean and a
heuristic function whose properties are not known, which of the following
algorithms are suitable for finding the optimal path?
OPTIONS :

<!-- page 12 -->

Depth First Search
Breadth First Search
Dijkstra's algorithm

Branch and Bound Search
A*
WA* for some w
Sparse Memory Graph Search (SMGS)

[11] Source: 02_BUNDLE 44_paper_2.pdf | Q#8 (ID: 6406532136631)

Question 8 :
6406532136631
Total Mark : 1.00 | Type : MSQ
If w is set to zero then wA* algorithm will __________ .
OPTIONS :
behave like Best-First Search
behave like Dijkstra's algorithm
always find the optimal path
sometimes find a suboptimal path

[12] Source: 02_BUNDLE 44_paper_2.pdf | Q#20 (ID: 6406532136643)

Question 20 :
6406532136643
Total Mark : 1.00 | Type : MCQ
What can you conclude about the given AND-OR decomposition?
OPTIONS :
The heuristic is admissible.
The heuristic is inadmissible.
The heuristic is sometimes admissible and sometimes inadmissible.

[13] Source: 02_BUNDLE 44_paper_2.pdf | Q#41 (ID: 6406532136664)

Question 41 :
6406532136664
Total Mark : 1.00 | Type : MCQ
If the given CSP is not already arc-consistent, then make it arc-consistent, and
then check if the resulting network is path consistent.
OPTIONS :
It is path consistent.
It is not path consistent.
Path consistency does not apply because the constraint graph has a cycle.

[14] Source: 03_BUNDLE 45_paper_1.pdf | Q#2 (ID: 6406531859399)

Question 2 : 6406531859399
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

<!-- page 13 -->

![image q0014 #1](../images/q0014/q0014_p013_01.png)


![image q0014 #2](../images/q0014/q0014_p013_02.png)


[15] Source: 03_BUNDLE 45_paper_1.pdf | Q#3 (ID: 6406531859400)

Question 3 :
6406531859400
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G Answers Case Sensitive :
No
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,D,G

![image q0015 #1](../images/q0015/q0015_p013_01.png)


[16] Source: 03_BUNDLE 45_paper_1.pdf | Q#7 (ID: 6406531859404)

Question 7 :
6406531859404

<!-- page 14 -->

Total Mark : 1.00 | Type : MCQ

Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[17] Source: 03_BUNDLE 45_paper_1.pdf | Q#17 (ID: 6406531859414)

Question 17 :
6406531859414
Total Mark : 1.00 | Type : MCQ
What can you conclude about the given AND-OR decomposition?
OPTIONS :
The heuristic is admissible.
The heuristic is inadmissible.
The heuristic is sometimes admissible and sometimes inadmissible.

![image q0017 #1](../images/q0017/q0017_p014_01.png)


[18] Source: 03_BUNDLE 45_paper_1.pdf | Q#33 (ID: 6406531859430)

Question 33 :
6406531859430
Total Mark : 1.00 | Type : MCQ
If the given CSP is not already arc consistent, make it arc consistent, then check if
it is path consistent.
OPTIONS :
It is path consistent.
It is not path consistent.
Path consistency does not apply because the constraint graph is cyclic.

[19] Source: 04_BUNDLE 32_paper_1.pdf | Q#3 (ID: 6406531433659)

Question 3 : 6406531433659
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in

<!-- page 15 -->

alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0019 #2](../images/q0019/q0019_p015_02.png)


[20] Source: 04_BUNDLE 32_paper_1.pdf | Q#4 (ID: 6406531433660)

Question 4 :
6406531433660
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F,G

<!-- page 16 -->

![image q0020 #1](../images/q0020/q0020_p016_01.png)


[21] Source: 04_BUNDLE 32_paper_1.pdf | Q#5 (ID: 6406531433661)

Question 5 :
6406531433661
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[22] Source: 04_BUNDLE 32_paper_1.pdf | Q#8 (ID: 6406531433664)

Question 8 :
6406531433664
Total Mark : 1.00 | Type : MCQ
Select the correct statement(s) about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[23] Source: 04_BUNDLE 32_paper_2.pdf | Q#3 (ID: 6406531433232)

Question 3 : 6406531433232
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-

<!-- page 17 -->

breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0023 #1](../images/q0023/q0023_p017_01.png)


[24] Source: 04_BUNDLE 32_paper_2.pdf | Q#4 (ID: 6406531433233)

Question 4 :
6406531433233
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F,G

![image q0024 #1](../images/q0024/q0024_p017_01.png)


<!-- page 18 -->

[25] Source: 04_BUNDLE 32_paper_2.pdf | Q#5 (ID: 6406531433234)

Question 5 :
6406531433234
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[26] Source: 04_BUNDLE 32_paper_2.pdf | Q#8 (ID: 6406531433237)

Question 8 :
6406531433237
Total Mark : 1.00 | Type : MCQ
Select the correct statement(s) about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[27] Source: 04_BUNDLE 32_paper_3.pdf | Q#3 (ID: 6406531424226)

Question 3 : 6406531424226
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start node is S and the goal node is G.
The MoveGen
function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker: If several
nodes have
the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start node is S and the goal node is G.
The MoveGen
function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker: If several
nodes have
the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0027 #1](../images/q0027/q0027_p018_01.png)


<!-- page 19 -->

![image q0027 #2](../images/q0027/q0027_p019_02.png)


[28] Source: 04_BUNDLE 32_paper_3.pdf | Q#4 (ID: 6406531424227)

Question 4 : 6406531424227
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

Accepted Answer : S,C,F,G

![image q0028 #1](../images/q0028/q0028_p019_01.png)


<!-- page 20 -->

![image q0028 #2](../images/q0028/q0028_p020_02.png)


[29] Source: 04_BUNDLE 32_paper_3.pdf | Q#5 (ID: 6406531424228)

Question 5 : 6406531424228
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[30] Source: 04_BUNDLE 32_paper_3.pdf | Q#8 (ID: 6406531424231)

Question 8 : 6406531424231
Total Mark : 1.00 | Type : MCQ
Select the correct statement(s) about the given graph.
OPTIONS :
Heuristic is admissible.

Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[31] Source: 04_BUNDLE 32_paper_4.pdf | Q#3 (ID: 6406531423363)

Question 3 : 6406531423363
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

<!-- page 21 -->

![image q0031 #1](../images/q0031/q0031_p021_01.png)


[32] Source: 04_BUNDLE 32_paper_4.pdf | Q#4 (ID: 6406531423364)

Question 4 :
6406531423364
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F,G

![image q0032 #1](../images/q0032/q0032_p021_01.png)


[33] Source: 04_BUNDLE 32_paper_4.pdf | Q#5 (ID: 6406531423365)

Question 5 :
6406531423365

<!-- page 22 -->

Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[34] Source: 04_BUNDLE 32_paper_4.pdf | Q#8 (ID: 6406531423368)

Question 8 :
6406531423368
Total Mark : 1.00 | Type : MCQ
Select the correct statement(s) about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[35] Source: 05_BUNDLE 27_paper_1.pdf | Q#3 (ID: 6406531250048)

Question 3 : 6406531250048
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0035 #1](../images/q0035/q0035_p022_01.png)


<!-- page 23 -->

[36] Source: 05_BUNDLE 27_paper_1.pdf | Q#4 (ID: 6406531250049)

Question 4 :
6406531250049
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

[37] Source: 05_BUNDLE 27_paper_1.pdf | Q#5 (ID: 6406531250050)

Question 5 :
6406531250050
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[38] Source: 05_BUNDLE 27_paper_1.pdf | Q#8 (ID: 6406531250053)

Question 8 :
6406531250053
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.

Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[39] Source: 05_BUNDLE 27_paper_2.pdf | Q#3 (ID: 6406531249574)

Question 3 : 6406531249574
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The start node is S and the goal node is G.
The MoveGen
function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker: If several
nodes have
the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The start node is S and the goal node is G.
The MoveGen
function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker: If several
nodes have
the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

<!-- page 24 -->

![image q0039 #1](../images/q0039/q0039_p024_01.png)


![image q0039 #2](../images/q0039/q0039_p024_02.png)


[40] Source: 05_BUNDLE 27_paper_2.pdf | Q#4 (ID: 6406531249575)

Question 4 : 6406531249575
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

[41] Source: 05_BUNDLE 27_paper_2.pdf | Q#5 (ID: 6406531249576)

Question 5 : 6406531249576
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma separated list of node labels. NO
SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 25 -->

Accepted Answer : S,B,E,G

[42] Source: 05_BUNDLE 27_paper_2.pdf | Q#8 (ID: 6406531249579)

Question 8 : 6406531249579
Total Mark : 1.00 | Type : MCQ

Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[43] Source: 05_BUNDLE 27_paper_3.pdf | Q#3 (ID: 6406531250724)

Question 3 : 6406531250724
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0043 #1](../images/q0043/q0043_p025_01.png)


[44] Source: 05_BUNDLE 27_paper_3.pdf | Q#4 (ID: 6406531250725)

Question 4 :
6406531250725
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.

<!-- page 26 -->

NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,F,G

![image q0044 #1](../images/q0044/q0044_p026_01.png)


[45] Source: 05_BUNDLE 27_paper_3.pdf | Q#5 (ID: 6406531250726)

Question 5 :
6406531250726
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[46] Source: 05_BUNDLE 27_paper_3.pdf | Q#8 (ID: 6406531250729)

Question 8 :
6406531250729
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[47] Source: 05_BUNDLE 27_paper_4.pdf | Q#3 (ID: 6406531250329)

Question 3 : 6406531250329
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in

<!-- page 27 -->

alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0047 #1](../images/q0047/q0047_p027_01.png)


[48] Source: 05_BUNDLE 27_paper_4.pdf | Q#4 (ID: 6406531250330)

Question 4 :
6406531250330
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,F,G

<!-- page 28 -->

![image q0048 #1](../images/q0048/q0048_p028_01.png)


[49] Source: 05_BUNDLE 27_paper_4.pdf | Q#5 (ID: 6406531250331)

Question 5 :
6406531250331
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[50] Source: 05_BUNDLE 27_paper_4.pdf | Q#8 (ID: 6406531250334)

Question 8 :
6406531250334
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[51] Source: 05_BUNDLE 27_paper_5.pdf | Q#3 (ID: 6406531245860)

Question 3 : 6406531245860
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-

<!-- page 29 -->

breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0051 #1](../images/q0051/q0051_p029_01.png)


[52] Source: 05_BUNDLE 27_paper_5.pdf | Q#4 (ID: 6406531245861)

Question 4 :
6406531245861
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

[53] Source: 05_BUNDLE 27_paper_5.pdf | Q#5 (ID: 6406531245862)

Question 5 :
6406531245862
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[54] Source: 05_BUNDLE 27_paper_5.pdf | Q#8 (ID: 6406531245865)

Question 8 :
6406531245865
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.

<!-- page 30 -->

Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[55] Source: 05_BUNDLE 27_paper_6.pdf | Q#3 (ID: 6406531245454)

Question 3 : 6406531245454
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0055 #1](../images/q0055/q0055_p030_01.png)


[56] Source: 05_BUNDLE 27_paper_6.pdf | Q#4 (ID: 6406531245455)

Question 4 :
6406531245455
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

[57] Source: 05_BUNDLE 27_paper_6.pdf | Q#5 (ID: 6406531245456)

Question 5 :
6406531245456
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma

<!-- page 31 -->

separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[58] Source: 05_BUNDLE 27_paper_6.pdf | Q#8 (ID: 6406531245459)

Question 8 :
6406531245459
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.

Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[59] Source: 05_BUNDLE 27_paper_7.pdf | Q#3 (ID: 6406531251592)

Question 3 : 6406531251592
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0059 #1](../images/q0059/q0059_p031_01.png)


[60] Source: 05_BUNDLE 27_paper_7.pdf | Q#4 (ID: 6406531251593)

<!-- page 32 -->

Question 4 :
6406531251593
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,F,G

![image q0060 #1](../images/q0060/q0060_p032_01.png)


[61] Source: 05_BUNDLE 27_paper_7.pdf | Q#5 (ID: 6406531251594)

Question 5 :
6406531251594
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[62] Source: 05_BUNDLE 27_paper_7.pdf | Q#8 (ID: 6406531251597)

Question 8 :
6406531251597
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[63] Source: 05_BUNDLE 27_paper_8.pdf | Q#3 (ID: 6406531251135)

<!-- page 33 -->

Question 3 : 6406531251135
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0063 #1](../images/q0063/q0063_p033_01.png)


[64] Source: 05_BUNDLE 27_paper_8.pdf | Q#4 (ID: 6406531251136)

Question 4 :
6406531251136
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,F,G

<!-- page 34 -->

![image q0064 #1](../images/q0064/q0064_p034_01.png)


[65] Source: 05_BUNDLE 27_paper_8.pdf | Q#5 (ID: 6406531251137)

Question 5 :
6406531251137
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[66] Source: 05_BUNDLE 27_paper_8.pdf | Q#8 (ID: 6406531251140)

Question 8 :
6406531251140
Total Mark : 1.00 | Type : MCQ
Select the correct statement about the given graph.
OPTIONS :
Heuristic is admissible.
Heuristic is not admissible.
Heuristic is admissible in some cases and not admissible in other cases.
There is not enough information to determine admissibility.

[67] Source: 06_BUNDLE 21_paper_1.pdf | Q#3 (ID: 6406531041198)

Question 3 : 6406531041198
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-

<!-- page 35 -->

breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

[68] Source: 06_BUNDLE 21_paper_1.pdf | Q#4 (ID: 6406531041199)

Question 4 :
6406531041199
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,H,G

[69] Source: 06_BUNDLE 21_paper_1.pdf | Q#5 (ID: 6406531041200)

Question 5 :
6406531041200
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,I,G

[70] Source: 06_BUNDLE 21_paper_1.pdf | Q#7 (ID: 6406531041202)

Question 7 :
6406531041202
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[71] Source: 06_BUNDLE 21_paper_1.pdf | Q#8 (ID: 6406531041203)

Question 8 :
6406531041203
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[72] Source: 06_BUNDLE 21_paper_2.pdf | Q#3 (ID: 6406531040774)

Question 3 : 6406531040774
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in

<!-- page 36 -->

alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0072 #1](../images/q0072/q0072_p036_01.png)


[73] Source: 06_BUNDLE 21_paper_2.pdf | Q#4 (ID: 6406531040775)

Question 4 :
6406531040775
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,H,G

[74] Source: 06_BUNDLE 21_paper_2.pdf | Q#5 (ID: 6406531040776)

Question 5 :
6406531040776
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,I,G

[75] Source: 06_BUNDLE 21_paper_2.pdf | Q#7 (ID: 6406531040778)

Question 7 :
6406531040778

<!-- page 37 -->

Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[76] Source: 06_BUNDLE 21_paper_2.pdf | Q#8 (ID: 6406531040779)

Question 8 :
6406531040779
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible

Cannot be determined

[77] Source: 06_BUNDLE 21_paper_3.pdf | Q#3 (ID: 6406531045898)

Question 3 : 6406531045898
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0077 #1](../images/q0077/q0077_p037_01.png)


<!-- page 38 -->

[78] Source: 06_BUNDLE 21_paper_3.pdf | Q#4 (ID: 6406531045899)

Question 4 :
6406531045899
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,A,G

[79] Source: 06_BUNDLE 21_paper_3.pdf | Q#5 (ID: 6406531045900)

Question 5 :
6406531045900
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,A,G

[80] Source: 06_BUNDLE 21_paper_3.pdf | Q#7 (ID: 6406531045902)

Question 7 :
6406531045902
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[81] Source: 06_BUNDLE 21_paper_3.pdf | Q#8 (ID: 6406531045903)

Question 8 :
6406531045903
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible

Cannot be determined

[82] Source: 06_BUNDLE 21_paper_4.pdf | Q#3 (ID: 6406531045468)

Question 3 : 6406531045468
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
SEARCH

<!-- page 39 -->

The figure shows a map on a uniform grid where each tile is 1x1 in size. The start
node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-
breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

![image q0082 #1](../images/q0082/q0082_p039_01.png)


[83] Source: 06_BUNDLE 21_paper_4.pdf | Q#4 (ID: 6406531045469)

Question 4 :
6406531045469
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,A,G

[84] Source: 06_BUNDLE 21_paper_4.pdf | Q#5 (ID: 6406531045470)

Question 5 :
6406531045470
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,A,G

[85] Source: 06_BUNDLE 21_paper_4.pdf | Q#7 (ID: 6406531045472)

Question 7 :
6406531045472
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :

<!-- page 40 -->

Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[86] Source: 06_BUNDLE 21_paper_4.pdf | Q#8 (ID: 6406531045473)

Question 8 :
6406531045473
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible

Cannot be determined

[87] Source: 07_BUNDLE 24_paper_1.pdf | Q#4 (ID: 640653904105)

Question 4 :
640653904105
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):

Answer
Accepted Answer : S,E,D,G

![image q0087 #1](../images/q0087/q0087_p040_01.png)


[88] Source: 07_BUNDLE 24_paper_1.pdf | Q#5 (ID: 640653904106)

Question 5 :
640653904106
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR

<!-- page 41 -->

EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,A,G

[89] Source: 07_BUNDLE 24_paper_1.pdf | Q#7 (ID: 640653904108)

Question 7 :
640653904108
Total Mark : 1.00 | Type : MSQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[90] Source: 07_BUNDLE 24_paper_1.pdf | Q#8 (ID: 640653904109)

Question 8 :
640653904109
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[91] Source: 07_BUNDLE 24_paper_2.pdf | Q#3 (ID: 640653907204)

Question 3 : 640653907204
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

<!-- page 42 -->

![image q0091 #1](../images/q0091/q0091_p042_01.png)


[92] Source: 07_BUNDLE 24_paper_2.pdf | Q#4 (ID: 640653907205)

Question 4 :
640653907205
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

Accepted Answer : S,E,D,C,G

![image q0092 #1](../images/q0092/q0092_p042_01.png)


[93] Source: 07_BUNDLE 24_paper_2.pdf | Q#5 (ID: 640653907206)

Question 5 :
640653907206
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma

<!-- page 43 -->

separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,G

[94] Source: 07_BUNDLE 24_paper_2.pdf | Q#7 (ID: 640653907208)

Question 7 :
640653907208
Total Mark : 1.00 | Type : MSQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[95] Source: 07_BUNDLE 24_paper_2.pdf | Q#8 (ID: 640653907209)

Question 8 :
640653907209
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[96] Source: 07_BUNDLE 24_paper_3.pdf | Q#3 (ID: 640653906765)

Question 3 : 640653906765
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

<!-- page 44 -->

![image q0096 #1](../images/q0096/q0096_p044_01.png)


[97] Source: 07_BUNDLE 24_paper_3.pdf | Q#4 (ID: 640653906766)

Question 4 :
640653906766
Total Mark : 1.00 | Type : SA

What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,D,C,G

![image q0097 #1](../images/q0097/q0097_p044_01.png)


[98] Source: 07_BUNDLE 24_paper_3.pdf | Q#5 (ID: 640653906767)

Question 5 :
640653906767
Total Mark : 1.00 | Type : SA

<!-- page 45 -->

What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,G

[99] Source: 07_BUNDLE 24_paper_3.pdf | Q#7 (ID: 640653906769)

Question 7 :
640653906769
Total Mark : 1.00 | Type : MSQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[100] Source: 07_BUNDLE 24_paper_3.pdf | Q#8 (ID: 640653906770)

Question 8 :
640653906770
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[101] Source: 07_BUNDLE 24_paper_4.pdf | Q#4 (ID: 640653907763)

Question 4 :
640653907763
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):

Answer
Accepted Answer : S,E,D,G

<!-- page 46 -->

![image q0101 #1](../images/q0101/q0101_p046_01.png)


[102] Source: 07_BUNDLE 24_paper_4.pdf | Q#5 (ID: 640653907764)

Question 5 :
640653907764
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,A,G

[103] Source: 07_BUNDLE 24_paper_4.pdf | Q#7 (ID: 640653907766)

Question 7 :
640653907766
Total Mark : 1.00 | Type : MSQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[104] Source: 07_BUNDLE 24_paper_4.pdf | Q#8 (ID: 640653907767)

Question 8 :
640653907767
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[105] Source: 08_BUNDLE 19_paper_1.pdf | Q#4 (ID: 640653815669)

<!-- page 47 -->

Question 4 :
640653815669
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,E,C,G

![image q0105 #1](../images/q0105/q0105_p047_01.png)


[106] Source: 08_BUNDLE 19_paper_1.pdf | Q#5 (ID: 640653815670)

Question 5 :
640653815670
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,H,F,G

[107] Source: 08_BUNDLE 19_paper_1.pdf | Q#7 (ID: 640653815672)

Question 7 :
640653815672
Total Mark : 1.00 | Type : MCQ

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[108] Source: 08_BUNDLE 19_paper_1.pdf | Q#8 (ID: 640653815673)

Question 8 :
640653815673

<!-- page 48 -->

Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[109] Source: 08_BUNDLE 19_paper_2.pdf | Q#4 (ID: 640653815276)

Question 4 :
640653815276
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,E,C,G

![image q0109 #1](../images/q0109/q0109_p048_01.png)


[110] Source: 08_BUNDLE 19_paper_2.pdf | Q#5 (ID: 640653815277)

Question 5 :
640653815277
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,H,F,G

[111] Source: 08_BUNDLE 19_paper_2.pdf | Q#7 (ID: 640653815279)

Question 7 :
640653815279
Total Mark : 1.00 | Type : MCQ

<!-- page 49 -->

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[112] Source: 08_BUNDLE 19_paper_2.pdf | Q#8 (ID: 640653815280)

Question 8 :
640653815280
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[113] Source: 08_BUNDLE 19_paper_3.pdf | Q#4 (ID: 640653821134)

Question 4 :
640653821134
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,E,C,G

![image q0113 #1](../images/q0113/q0113_p049_01.png)


[114] Source: 08_BUNDLE 19_paper_3.pdf | Q#5 (ID: 640653821135)

Question 5 :
640653821135
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR

<!-- page 50 -->

EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,H,F,G

[115] Source: 08_BUNDLE 19_paper_3.pdf | Q#7 (ID: 640653821137)

Question 7 :
640653821137
Total Mark : 1.00 | Type : MCQ

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[116] Source: 08_BUNDLE 19_paper_3.pdf | Q#8 (ID: 640653821138)

Question 8 :
640653821138
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[117] Source: 08_BUNDLE 19_paper_4.pdf | Q#4 (ID: 640653820753)

Question 4 :
640653820753
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,E,C,G

<!-- page 51 -->

![image q0117 #1](../images/q0117/q0117_p051_01.png)


[118] Source: 08_BUNDLE 19_paper_4.pdf | Q#5 (ID: 640653820754)

Question 5 :
640653820754
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,H,F,G

[119] Source: 08_BUNDLE 19_paper_4.pdf | Q#7 (ID: 640653820756)

Question 7 :
640653820756
Total Mark : 1.00 | Type : MCQ

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
Best First Search
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these.

[120] Source: 08_BUNDLE 19_paper_4.pdf | Q#8 (ID: 640653820757)

Question 8 :
640653820757
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible.
Inadmissible.
Partly admissible and partly inadmissible.
Cannot be determined.

[121] Source: 09_BUNDLE 10_paper_1.pdf | Q#3 (ID: 640653701384)

<!-- page 52 -->

Question 3 : 640653701384
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

![image q0121 #1](../images/q0121/q0121_p052_01.png)


[122] Source: 09_BUNDLE 10_paper_1.pdf | Q#4 (ID: 640653701385)

Question 4 :
640653701385
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR

EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

<!-- page 53 -->

![image q0122 #1](../images/q0122/q0122_p053_01.png)


[123] Source: 09_BUNDLE 10_paper_1.pdf | Q#5 (ID: 640653701386)

Question 5 :
640653701386
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,D,G

[124] Source: 09_BUNDLE 10_paper_1.pdf | Q#8 (ID: 640653701389)

Question 8 :
640653701389
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[125] Source: 09_BUNDLE 10_paper_2.pdf | Q#3 (ID: 640653696510)

Question 3 : 640653696510
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

<!-- page 54 -->

![image q0125 #1](../images/q0125/q0125_p054_01.png)


[126] Source: 09_BUNDLE 10_paper_2.pdf | Q#4 (ID: 640653696511)

Question 4 :
640653696511
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

![image q0126 #1](../images/q0126/q0126_p054_01.png)


[127] Source: 09_BUNDLE 10_paper_2.pdf | Q#5 (ID: 640653696512)

Question 5 :
640653696512
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 55 -->

Accepted Answer : S,C,D,G

[128] Source: 09_BUNDLE 10_paper_2.pdf | Q#8 (ID: 640653696515)

Question 8 :
640653696515
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[129] Source: 09_BUNDLE 10_paper_3.pdf | Q#3 (ID: 640653696105)

Question 3 : 640653696105
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

![image q0129 #1](../images/q0129/q0129_p055_01.png)


[130] Source: 09_BUNDLE 10_paper_3.pdf | Q#4 (ID: 640653696106)

Question 4 :
640653696106
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

<!-- page 56 -->

![image q0130 #1](../images/q0130/q0130_p056_01.png)


[131] Source: 09_BUNDLE 10_paper_3.pdf | Q#5 (ID: 640653696107)

Question 5 :
640653696107
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,D,G

[132] Source: 09_BUNDLE 10_paper_3.pdf | Q#8 (ID: 640653696110)

Question 8 :
640653696110
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[133] Source: 09_BUNDLE 10_paper_4.pdf | Q#3 (ID: 640653698858)

Question 3 : 640653698858
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

<!-- page 57 -->

![image q0133 #1](../images/q0133/q0133_p057_01.png)


[134] Source: 09_BUNDLE 10_paper_4.pdf | Q#4 (ID: 640653698859)

Question 4 :
640653698859
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

![image q0134 #1](../images/q0134/q0134_p057_01.png)


[135] Source: 09_BUNDLE 10_paper_4.pdf | Q#5 (ID: 640653698860)

Question 5 :
640653698860
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 58 -->

Accepted Answer : S,C,D,G

[136] Source: 09_BUNDLE 10_paper_4.pdf | Q#8 (ID: 640653698863)

Question 8 :
640653698863
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[137] Source: 09_BUNDLE 10_paper_5.pdf | Q#3 (ID: 640653698465)

Question 3 : 640653698465
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

![image q0137 #1](../images/q0137/q0137_p058_01.png)


[138] Source: 09_BUNDLE 10_paper_5.pdf | Q#4 (ID: 640653698466)

Question 4 :
640653698466
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

<!-- page 59 -->

![image q0138 #1](../images/q0138/q0138_p059_01.png)


[139] Source: 09_BUNDLE 10_paper_5.pdf | Q#5 (ID: 640653698467)

Question 5 :
640653698467
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,D,G

[140] Source: 09_BUNDLE 10_paper_5.pdf | Q#8 (ID: 640653698470)

Question 8 :
640653698470
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[141] Source: 09_BUNDLE 10_paper_6.pdf | Q#3 (ID: 640653699665)

Question 3 : 640653699665
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size.
The start node is S and the goal node is G. The MoveGen function returns nodes in
alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several nodes have the same cost, use node labels to break the tie. Based on
the above data, answer the given subquestions.

<!-- page 60 -->

![image q0141 #1](../images/q0141/q0141_p060_01.png)


[142] Source: 09_BUNDLE 10_paper_6.pdf | Q#4 (ID: 640653699666)

Question 4 :
640653699666
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,F,G

![image q0142 #1](../images/q0142/q0142_p060_01.png)


[143] Source: 09_BUNDLE 10_paper_6.pdf | Q#5 (ID: 640653699667)

Question 5 :
640653699667
Total Mark : 1.00 | Type : SA

<!-- page 61 -->

What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,B,F,G

[144] Source: 09_BUNDLE 10_paper_6.pdf | Q#8 (ID: 640653699670)

Question 8 :
640653699670
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[145] Source: 09_BUNDLE 10_paper_7.pdf | Q#3 (ID: 640653699252)

Question 3 : 640653699252
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size. The start node is S and the goal
node is G. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several
nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 1x1 in size. The start node is S and the goal
node is G. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several
nodes have the same cost, use node labels to break the tie. Based on the above data, answer the given
subquestions.

![image q0145 #1](../images/q0145/q0145_p061_01.png)


<!-- page 62 -->

![image q0145 #2](../images/q0145/q0145_p062_02.png)


[146] Source: 09_BUNDLE 10_paper_7.pdf | Q#4 (ID: 640653699253)

Question 4 : 640653699253
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,F,G

![image q0146 #1](../images/q0146/q0146_p062_01.png)


<!-- page 63 -->

![image q0146 #2](../images/q0146/q0146_p063_02.png)


[147] Source: 09_BUNDLE 10_paper_7.pdf | Q#5 (ID: 640653699254)

Question 5 : 640653699254
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma separated list of node labels. NO
SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,B,F,G

[148] Source: 09_BUNDLE 10_paper_7.pdf | Q#8 (ID: 640653699257)

Question 8 : 640653699257
Total Mark : 1.00 | Type : MCQ
What can you say about the heuristic function for the given graph?
OPTIONS :
Admissible
Inadmissible
Partly admissible and partly inadmissible
Cannot be determined

[149] Source: 10_BUNDLE 11_paper_1.pdf | Q#2 (ID: 640653614389)

Question 2 : 640653614389
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 10x10 in
size. The start node is S and the goal node is G. The MoveGen function returns
nodes in alphabetical order. Use Manhattan Distance as the heuristic function.
Tie-breaker: If several nodes have the same cost, use node labels to break the tie.

SEARCH The figure shows a map on a uniform grid where each tile is 10x10 in
size. The start node is S and the goal node is G. The MoveGen function returns
nodes in alphabetical order. Use Manhattan Distance as the heuristic function.
Tie-breaker: If several nodes have the same cost, use node labels to break the tie.
Based on the above data, answer the given subquestions.

<!-- page 64 -->

![image q0149 #1](../images/q0149/q0149_p064_01.png)


[150] Source: 10_BUNDLE 11_paper_1.pdf | Q#4 (ID: 640653614391)

Question 4 :
640653614391
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a
comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

[151] Source: 10_BUNDLE 11_paper_1.pdf | Q#5 (ID: 640653614392)

Question 5 :
640653614392
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,E,G

[152] Source: 10_BUNDLE 11_paper_2.pdf | Q#2 (ID: 640653614019)

Question 2 : 640653614019
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH The figure shows a map on a uniform grid where each tile is 10x10 in size. The start node is S and the goal
node is G. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several
nodes have the same cost, use node labels to break the tie.
SEARCH The figure shows a map on a uniform grid where each tile is 10x10 in size. The start node is S and the goal
node is G. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as the heuristic function. Tie-breaker:
If several
nodes have the same cost, use node labels to break the tie. Based on the above data, answer the given

<!-- page 65 -->

subquestions.

[153] Source: 10_BUNDLE 11_paper_2.pdf | Q#4 (ID: 640653614021)

Question 4 : 640653614021
Total Mark : 1.00 | Type : SA
What is the path found by the Best First Search algorithm? Enter the path as a comma separated list of node labels.
NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,D,G

![image q0153 #1](../images/q0153/q0153_p065_01.png)


[154] Source: 10_BUNDLE 11_paper_2.pdf | Q#5 (ID: 640653614022)

Question 5 : 640653614022
Total Mark : 1.00 | Type : SA
What is the path found by A* search algorithm? Enter the path as a comma separated list of node labels. NO
SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer

Accepted Answer : S,B,E,G

<!-- page 66 -->

![image q0154 #1](../images/q0154/q0154_p066_01.png)


[155] Source: 11_BUNDLE 22_paper_1.pdf | Q#9 (ID: 640653565036)

Question 9 : 640653565036
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH FOR OPTIMAL SOLUTION
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G and the cost of each edge is 15 units. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as
the heuristic function. Where necessary, use node labels to break ties.
SEARCH FOR OPTIMAL SOLUTION
The figure shows a map on a uniform grid where each tile is 10x10 in size. The
start node is S and the goal node is G and the cost of each edge is 15 units. The
MoveGen function returns nodes in alphabetical order. Use Manhattan Distance as
the heuristic function. Where necessary, use node labels to break ties. Based on
the above data, answer the given subquestions.

![image q0155 #1](../images/q0155/q0155_p066_01.png)


[156] Source: 11_BUNDLE 22_paper_1.pdf | Q#10 (ID: 640653565037)

<!-- page 67 -->

Question 10 :
640653565037
Total Mark : 1.00 | Type : SA
What is the path found by A*? Enter the path as a comma separated list of node
labels. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F,K,G

[157] Source: 11_BUNDLE 22_paper_1.pdf | Q#11 (ID: 640653565038)

Question 11 :
640653565038
Total Mark : 1.00 | Type : SA
What is the cost of the path found by A*? Enter an integer. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 17
Answer (Numeric):
Answer
Accepted Answer : 60

[158] Source: 11_BUNDLE 22_paper_1.pdf | Q#12 (ID: 640653565039)

Question 12 :
640653565039
Total Mark : 1.00 | Type : MCQ

Is the Manhattan Distance admissible for the given problem?
OPTIONS :
Yes
No
Cannot be determined

<!-- page 68 -->

4. Branch-and-Bound (Graph Search) (51 Questions)

[1] Source: 03_BUNDLE 45_paper_1.pdf | Q#5 (ID: 6406531859402)

Question 5 :
6406531859402
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z,G Answers Case Sensitive :
No
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[2] Source: 04_BUNDLE 32_paper_1.pdf | Q#6 (ID: 6406531433662)

Question 6 :
6406531433662
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,B,S,B,S,B,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[3] Source: 04_BUNDLE 32_paper_2.pdf | Q#6 (ID: 6406531433235)

Question 6 :
6406531433235
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,B,S,B,S,B,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[4] Source: 04_BUNDLE 32_paper_3.pdf | Q#6 (ID: 6406531424229)

Question 6 : 6406531424229
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as a comma separated list of node
labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like S,B,S,B,S,B,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

<!-- page 69 -->

[5] Source: 04_BUNDLE 32_paper_4.pdf | Q#6 (ID: 6406531423366)

Question 6 :
6406531423366
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,B,S,B,S,B,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A,E,G

[6] Source: 05_BUNDLE 27_paper_1.pdf | Q#6 (ID: 6406531250051)

Question 6 :
6406531250051
Total Mark : 1.00 | Type : SA

What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[7] Source: 05_BUNDLE 27_paper_1.pdf | Q#7 (ID: 6406531250052)

Question 7 :
6406531250052
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[8] Source: 05_BUNDLE 27_paper_2.pdf | Q#6 (ID: 6406531249577)

Question 6 : 6406531249577
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as a comma separated list of node
labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[9] Source: 05_BUNDLE 27_paper_2.pdf | Q#7 (ID: 6406531249578)

Question 7 : 6406531249578
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?

<!-- page 70 -->

OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[10] Source: 05_BUNDLE 27_paper_3.pdf | Q#6 (ID: 6406531250727)

Question 6 :
6406531250727
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,G

[11] Source: 05_BUNDLE 27_paper_3.pdf | Q#7 (ID: 6406531250728)

Question 7 :
6406531250728
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[12] Source: 05_BUNDLE 27_paper_4.pdf | Q#6 (ID: 6406531250332)

Question 6 :
6406531250332
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,G

[13] Source: 05_BUNDLE 27_paper_4.pdf | Q#7 (ID: 6406531250333)

Question 7 :
6406531250333
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

<!-- page 71 -->

[14] Source: 05_BUNDLE 27_paper_5.pdf | Q#6 (ID: 6406531245863)

Question 6 :
6406531245863
Total Mark : 1.00 | Type : SA

What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[15] Source: 05_BUNDLE 27_paper_5.pdf | Q#7 (ID: 6406531245864)

Question 7 :
6406531245864
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[16] Source: 05_BUNDLE 27_paper_6.pdf | Q#6 (ID: 6406531245457)

Question 6 :
6406531245457
Total Mark : 1.00 | Type : SA

What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[17] Source: 05_BUNDLE 27_paper_6.pdf | Q#7 (ID: 6406531245458)

Question 7 :
6406531245458
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[18] Source: 05_BUNDLE 27_paper_7.pdf | Q#6 (ID: 6406531251595)

Question 6 :
6406531251595
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as

<!-- page 72 -->

a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,G

[19] Source: 05_BUNDLE 27_paper_7.pdf | Q#7 (ID: 6406531251596)

Question 7 :
6406531251596
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[20] Source: 05_BUNDLE 27_paper_8.pdf | Q#6 (ID: 6406531251138)

Question 6 :
6406531251138
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,G

[21] Source: 05_BUNDLE 27_paper_8.pdf | Q#7 (ID: 6406531251139)

Question 7 :
6406531251139
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[22] Source: 06_BUNDLE 21_paper_1.pdf | Q#6 (ID: 6406531041201)

Question 6 :
6406531041201
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like
S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer

<!-- page 73 -->

format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

[23] Source: 06_BUNDLE 21_paper_2.pdf | Q#6 (ID: 6406531040777)

Question 6 :
6406531040777
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like

S,A,S,A,S,A,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,D,G

[24] Source: 06_BUNDLE 21_paper_3.pdf | Q#6 (ID: 6406531045901)

Question 6 :
6406531045901
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like

S,F,S,F,S,F,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,E,C,G

[25] Source: 06_BUNDLE 21_paper_4.pdf | Q#6 (ID: 6406531045471)

Question 6 :
6406531045471
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels.
Use the Branch-and-Bound variation that avoids cyclic expansions like

S,F,S,F,S,F,...
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: S,X,Y,Z,G
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,E,C,G

[26] Source: 07_BUNDLE 24_paper_1.pdf | Q#6 (ID: 640653904107)

Question 6 :
640653904107
Total Mark : 1.00 | Type : SA

<!-- page 74 -->

What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,A,G

[27] Source: 07_BUNDLE 24_paper_2.pdf | Q#6 (ID: 640653907207)

Question 6 :
640653907207
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,G

[28] Source: 07_BUNDLE 24_paper_3.pdf | Q#6 (ID: 640653906768)

Question 6 :
640653906768
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,G

[29] Source: 07_BUNDLE 24_paper_4.pdf | Q#6 (ID: 640653907765)

Question 6 :
640653907765
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,F,C,A,G

[30] Source: 08_BUNDLE 19_paper_1.pdf | Q#6 (ID: 640653815671)

Question 6 :
640653815671
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,… NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format:S,X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 75 -->

Accepted Answer : S,A,B,G

[31] Source: 08_BUNDLE 19_paper_2.pdf | Q#6 (ID: 640653815278)

Question 6 :
640653815278
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,… NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format:S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,G

[32] Source: 08_BUNDLE 19_paper_3.pdf | Q#6 (ID: 640653821136)

Question 6 :
640653821136
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,… NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format:S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,G

[33] Source: 08_BUNDLE 19_paper_4.pdf | Q#6 (ID: 640653820755)

Question 6 :
640653820755
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,… NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format:S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B,G

[34] Source: 09_BUNDLE 10_paper_1.pdf | Q#6 (ID: 640653701387)

Question 6 :
640653701387
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,F,H,I,G

[35] Source: 09_BUNDLE 10_paper_1.pdf | Q#7 (ID: 640653701388)

Question 7 :
640653701388
Total Mark : 1.00 | Type : MCQ

<!-- page 76 -->

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[36] Source: 09_BUNDLE 10_paper_2.pdf | Q#6 (ID: 640653696513)

Question 6 :
640653696513
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,F,H,I,G

[37] Source: 09_BUNDLE 10_paper_2.pdf | Q#7 (ID: 640653696514)

Question 7 :
640653696514
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[38] Source: 09_BUNDLE 10_paper_3.pdf | Q#6 (ID: 640653696108)

Question 6 :
640653696108
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,F,H,I,G

[39] Source: 09_BUNDLE 10_paper_3.pdf | Q#7 (ID: 640653696109)

Question 7 :
640653696109
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[40] Source: 09_BUNDLE 10_paper_4.pdf | Q#6 (ID: 640653698861)

Question 6 :
640653698861
Total Mark : 1.00 | Type : SA

<!-- page 77 -->

What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,F,H,I,G

[41] Source: 09_BUNDLE 10_paper_4.pdf | Q#7 (ID: 640653698862)

Question 7 :
640653698862
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[42] Source: 09_BUNDLE 10_paper_5.pdf | Q#6 (ID: 640653698468)

Question 6 :
640653698468
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,E,F,H,I,G

[43] Source: 09_BUNDLE 10_paper_5.pdf | Q#7 (ID: 640653698469)

Question 7 :
640653698469
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[44] Source: 09_BUNDLE 10_paper_6.pdf | Q#6 (ID: 640653699668)

Question 6 :
640653699668
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,D,E,H,I,G

[45] Source: 09_BUNDLE 10_paper_6.pdf | Q#7 (ID: 640653699669)

<!-- page 78 -->

Question 7 :
640653699669
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[46] Source: 09_BUNDLE 10_paper_7.pdf | Q#6 (ID: 640653699255)

Question 6 : 640653699255
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as a comma separated list of node
labels. Use the
Branch-and-Bound variation that avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS,
BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,D,E,H,I,G

[47] Source: 09_BUNDLE 10_paper_7.pdf | Q#7 (ID: 640653699256)

Question 7 : 640653699256
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[48] Source: 10_BUNDLE 11_paper_1.pdf | Q#6 (ID: 640653614393)

Question 6 :
640653614393
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as
a comma separated list of node labels. Use the Branch-and-Bound variation that
avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[49] Source: 10_BUNDLE 11_paper_1.pdf | Q#7 (ID: 640653614394)

Question 7 :
640653614394
Total Mark : 1.00 | Type : MCQ

For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

[50] Source: 10_BUNDLE 11_paper_2.pdf | Q#6 (ID: 640653614023)

<!-- page 79 -->

Question 6 : 640653614023
Total Mark : 1.00 | Type : SA
What is the path found by Branch-and-Bound search algorithm? Enter the path as a comma separated list of node
labels. Use the
Branch-and-Bound variation that avoids cyclic expansions like S,A,S,A,S,A,... NO SPACES, TABS, DOTS,
BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C,F,G

[51] Source: 10_BUNDLE 11_paper_2.pdf | Q#7 (ID: 640653614024)

Question 7 : 640653614024
Total Mark : 1.00 | Type : MCQ
For the given map, which algorithm finds the shortest path from S to G?
OPTIONS :
A* Search Algorithm
Branch-and-Bound Search Algorithm
None of these

<!-- page 80 -->

5. TSP via Branch-and-Bound (177 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#3 (ID: 6406532280125)

Question 3 :
6406532280125
Total Mark : 1.00 | Type : MCQ
Is it possible to construct a TSP tour by traversing only along the edges in the
graph?
OPTIONS :
Yes.
No.
Cannot be determined.

[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#3 (ID: 6406532265725)

Question 3 :
6406532265725
Total Mark : 1.00 | Type : SA
How many distinct TSP tours can be constructed by traversing only along the
edges in the graph? Give a precise and concise answer. Answers Case Sensitive :
Yes
Answer (Alphanumeric):
Answer
Accepted Answer : 0

[3] Source: 04_BUNDLE 32_paper_1.pdf | Q#9 (ID: 6406531433665)

Question 9 : 6406531433665
Total Mark : 0.00 | Type : COMPREHENSION
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and
a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and

a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

<!-- page 81 -->

![image q0003 #1](../images/q0003/q0003_p081_01.png)


[4] Source: 04_BUNDLE 32_paper_1.pdf | Q#10 (ID: 6406531433666)

Question 10 :
6406531433666
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP BnB algorithm. Enter the nodes (node
reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d2,b2

[5] Source: 04_BUNDLE 32_paper_1.pdf | Q#11 (ID: 6406531433667)

Question 11 :
6406531433667
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour? Enter the node reference number in the
text box, or enter NIL if it is not possible to determine the optimal tour.
Enter a node reference number. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: a9
Answer (Alphanumeric):
Answer
Accepted Answer : d5

[6] Source: 04_BUNDLE 32_paper_1.pdf | Q#12 (ID: 6406531433668)

Question 12 :
6406531433668
Total Mark : 1.00 | Type : SA
What is the cost of the optimal tour? Enter the cost of the optimal tour in the text
box, or enter NIL if it is not possible to determine the optimal tour.
Enter an integer. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 42
Answer (Alphanumeric):
Answer

<!-- page 82 -->

Accepted Answer : 366

[7] Source: 04_BUNDLE 32_paper_1.pdf | Q#13 (ID: 6406531433669)

Question 13 :
6406531433669
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 5

[8] Source: 04_BUNDLE 32_paper_1.pdf | Q#14 (ID: 6406531433670)

Question 14 :
6406531433670
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,C,E

[9] Source: 04_BUNDLE 32_paper_2.pdf | Q#9 (ID: 6406531433238)

Question 9 : 6406531433238
Total Mark : 0.00 | Type : COMPREHENSION
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and
a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and

a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

<!-- page 83 -->

![image q0009 #1](../images/q0009/q0009_p083_01.png)


[10] Source: 04_BUNDLE 32_paper_2.pdf | Q#10 (ID: 6406531433239)

Question 10 :
6406531433239
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP BnB algorithm. Enter the nodes (node
reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d2,b2

[11] Source: 04_BUNDLE 32_paper_2.pdf | Q#11 (ID: 6406531433240)

Question 11 :
6406531433240
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour? Enter the node reference number in the
text box, or enter NIL if it is not possible to determine the optimal tour.
Enter a node reference number. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: a9
Answer (Alphanumeric):
Answer
Accepted Answer : d5

[12] Source: 04_BUNDLE 32_paper_2.pdf | Q#12 (ID: 6406531433241)

Question 12 :
6406531433241
Total Mark : 1.00 | Type : SA
What is the cost of the optimal tour? Enter the cost of the optimal tour in the text
box, or enter NIL if it is not possible to determine the optimal tour.
Enter an integer. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 42
Answer (Alphanumeric):
Answer

<!-- page 84 -->

Accepted Answer : 366

[13] Source: 04_BUNDLE 32_paper_2.pdf | Q#13 (ID: 6406531433242)

Question 13 :
6406531433242
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 5

[14] Source: 04_BUNDLE 32_paper_2.pdf | Q#14 (ID: 6406531433243)

Question 14 :
6406531433243
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,C,E

[15] Source: 04_BUNDLE 32_paper_3.pdf | Q#9 (ID: 6406531424232)

Question 9 : 6406531424232
Total Mark : 0.00 | Type : COMPREHENSION
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so on. The BnB search tree (at the
point when the
algorithm discovers the optimal tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and a unique reference number (a1,
b1, ..., c1, ..., d1, ...,
e1, e2). Use the reference numbers to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions based on the information gleaned
from the
search tree.
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so on. The BnB search tree (at the
point when the
algorithm discovers the optimal tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and a unique reference number (a1,
b1, ..., c1, ..., d1, ...,
e1, e2). Use the reference numbers to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions based on the information gleaned
from the
search tree.

<!-- page 85 -->

![image q0015 #2](../images/q0015/q0015_p085_02.png)


[16] Source: 04_BUNDLE 32_paper_3.pdf | Q#10 (ID: 6406531424233)

Question 10 : 6406531424233
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to 5th node) that are refined by the
TSP BnB
algorithm. Enter the nodes (node reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS.
Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer

Accepted Answer : b1,c1,d2,b2

![image q0016 #1](../images/q0016/q0016_p085_01.png)


[17] Source: 04_BUNDLE 32_paper_3.pdf | Q#11 (ID: 6406531424234)

<!-- page 86 -->

Question 11 : 6406531424234
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour? Enter the node reference number in the text box, or enter NIL if it is not
possible to
determine the optimal tour.
Enter a node reference number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: a9
Answer (Alphanumeric):
Answer
Accepted Answer : d5

[18] Source: 04_BUNDLE 32_paper_3.pdf | Q#12 (ID: 6406531424235)

Question 12 : 6406531424235
Total Mark : 1.00 | Type : SA
What is the cost of the optimal tour? Enter the cost of the optimal tour in the text box, or enter NIL if it is not possible
to determine
the optimal tour.
Enter an integer. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 366

[19] Source: 04_BUNDLE 32_paper_3.pdf | Q#13 (ID: 6406531424236)

Question 13 : 6406531424236
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in the text box, or enter NIL if it is not
possible to
determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 5

[20] Source: 04_BUNDLE 32_paper_3.pdf | Q#14 (ID: 6406531424237)

Question 14 : 6406531424237
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the path representation in the text box, or
enter NIL if
it is not possible to determine the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer
format: A,B,C
Answer (Alphanumeric):

Answer
Accepted Answer : A,B,D,C,E

[21] Source: 04_BUNDLE 32_paper_4.pdf | Q#9 (ID: 6406531423369)

Question 9 : 6406531423369
Total Mark : 0.00 | Type : COMPREHENSION
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and

<!-- page 87 -->

a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below.
Each node in the search tree displays an edge (either XY or ¬XY), a cost value, and

a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2). Use the reference numbers
to break ties. When required, use reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

![image q0021 #1](../images/q0021/q0021_p087_01.png)


[22] Source: 04_BUNDLE 32_paper_4.pdf | Q#10 (ID: 6406531423370)

Question 10 :
6406531423370
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP BnB algorithm. Enter the nodes (node
reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d2,b2

[23] Source: 04_BUNDLE 32_paper_4.pdf | Q#11 (ID: 6406531423371)

Question 11 :
6406531423371
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour? Enter the node reference number in the
text box, or enter NIL if it is not possible to determine the optimal tour.
Enter a node reference number. NO SPACES, TABS, DOTS, BRACKETS OR

<!-- page 88 -->

EXTRANEOUS CHARACTERS. Answer format: a9
Answer (Alphanumeric):
Answer
Accepted Answer : d5

[24] Source: 04_BUNDLE 32_paper_4.pdf | Q#12 (ID: 6406531423372)

Question 12 :
6406531423372
Total Mark : 1.00 | Type : SA
What is the cost of the optimal tour? Enter the cost of the optimal tour in the text
box, or enter NIL if it is not possible to determine the optimal tour.
Enter an integer. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 366

[25] Source: 04_BUNDLE 32_paper_4.pdf | Q#13 (ID: 6406531423373)

Question 13 :
6406531423373
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Alphanumeric):
Answer
Accepted Answer : 5

[26] Source: 04_BUNDLE 32_paper_4.pdf | Q#14 (ID: 6406531423374)

Question 14 :
6406531423374
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,C,E

[27] Source: 05_BUNDLE 27_paper_1.pdf | Q#9 (ID: 6406531250054)

Question 9 : 6406531250054
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

<!-- page 89 -->

![image q0027 #3](../images/q0027/q0027_p089_03.png)


[28] Source: 05_BUNDLE 27_paper_1.pdf | Q#10 (ID: 6406531250055)

Question 10 :
6406531250055
Total Mark : 1.00 | Type : SA
In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

[29] Source: 05_BUNDLE 27_paper_1.pdf | Q#11 (ID: 6406531250056)

Question 11 :
6406531250056
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e3,390

[30] Source: 05_BUNDLE 27_paper_1.pdf | Q#12 (ID: 6406531250057)

Question 12 :
6406531250057
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):

<!-- page 90 -->

Answer
Accepted Answer : 5

[31] Source: 05_BUNDLE 27_paper_1.pdf | Q#13 (ID: 6406531250058)

Question 13 :
6406531250058
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,C,B,E

[32] Source: 05_BUNDLE 27_paper_2.pdf | Q#9 (ID: 6406531249580)

Question 9 : 6406531249580
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

![image q0032 #2](../images/q0032/q0032_p090_02.png)


[33] Source: 05_BUNDLE 27_paper_2.pdf | Q#10 (ID: 6406531249581)

Question 10 : 6406531249581
Total Mark : 1.00 | Type : SA
In the given search problem, how many nodes were refined in order to discover the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):

Answer
Accepted Answer : ["7", "8"]

<!-- page 91 -->

![image q0033 #1](../images/q0033/q0033_p091_01.png)


[34] Source: 05_BUNDLE 27_paper_2.pdf | Q#11 (ID: 6406531249582)

Question 11 : 6406531249582
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour? Enter the node reference number
and the tour
cost in the text box, or enter NIL if it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR
EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e3,390

[35] Source: 05_BUNDLE 27_paper_2.pdf | Q#12 (ID: 6406531249583)

Question 12 : 6406531249583
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in the text box, or enter NIL if it is not
possible to
determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[36] Source: 05_BUNDLE 27_paper_2.pdf | Q#13 (ID: 6406531249584)

Question 13 : 6406531249584
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the path representation in the text box, or
enter NIL if
it is not possible to determine the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer
format: A,B,C
Answer (Alphanumeric):
Answer

<!-- page 92 -->

Accepted Answer : A,D,C,B,E

[37] Source: 05_BUNDLE 27_paper_3.pdf | Q#9 (ID: 6406531250730)

Question 9 : 6406531250730
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

![image q0037 #1](../images/q0037/q0037_p092_01.png)


[38] Source: 05_BUNDLE 27_paper_3.pdf | Q#10 (ID: 6406531250731)

Question 10 :
6406531250731
Total Mark : 1.00 | Type : SA

In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

<!-- page 93 -->

![image q0038 #1](../images/q0038/q0038_p093_01.png)


[39] Source: 05_BUNDLE 27_paper_3.pdf | Q#11 (ID: 6406531250732)

Question 11 :
6406531250732
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,434

[40] Source: 05_BUNDLE 27_paper_3.pdf | Q#12 (ID: 6406531250733)

Question 12 :
6406531250733
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[41] Source: 05_BUNDLE 27_paper_3.pdf | Q#13 (ID: 6406531250734)

Question 13 :
6406531250734
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,

<!-- page 94 -->

BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[42] Source: 05_BUNDLE 27_paper_4.pdf | Q#9 (ID: 6406531250335)

Question 9 : 6406531250335
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

![image q0042 #1](../images/q0042/q0042_p094_01.png)


[43] Source: 05_BUNDLE 27_paper_4.pdf | Q#10 (ID: 6406531250336)

Question 10 :
6406531250336
Total Mark : 1.00 | Type : SA

In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

<!-- page 95 -->

![image q0043 #2](../images/q0043/q0043_p095_02.png)


[44] Source: 05_BUNDLE 27_paper_4.pdf | Q#11 (ID: 6406531250337)

Question 11 :
6406531250337
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,434

[45] Source: 05_BUNDLE 27_paper_4.pdf | Q#12 (ID: 6406531250338)

Question 12 :
6406531250338
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[46] Source: 05_BUNDLE 27_paper_4.pdf | Q#13 (ID: 6406531250339)

Question 13 :
6406531250339
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,

<!-- page 96 -->

BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[47] Source: 05_BUNDLE 27_paper_5.pdf | Q#9 (ID: 6406531245866)

Question 9 : 6406531245866
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

![image q0047 #2](../images/q0047/q0047_p096_02.png)


[48] Source: 05_BUNDLE 27_paper_5.pdf | Q#10 (ID: 6406531245867)

Question 10 :
6406531245867
Total Mark : 1.00 | Type : SA
In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

[49] Source: 05_BUNDLE 27_paper_5.pdf | Q#11 (ID: 6406531245868)

Question 11 :
6406531245868
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer

<!-- page 97 -->

Accepted Answer : e3,390

[50] Source: 05_BUNDLE 27_paper_5.pdf | Q#12 (ID: 6406531245869)

Question 12 :
6406531245869
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[51] Source: 05_BUNDLE 27_paper_5.pdf | Q#13 (ID: 6406531245870)

Question 13 :
6406531245870
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,C,B,E

[52] Source: 05_BUNDLE 27_paper_6.pdf | Q#9 (ID: 6406531245460)

Question 9 : 6406531245460
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

![image q0052 #1](../images/q0052/q0052_p097_01.png)


[53] Source: 05_BUNDLE 27_paper_6.pdf | Q#10 (ID: 6406531245461)

<!-- page 98 -->

Question 10 :
6406531245461
Total Mark : 1.00 | Type : SA
In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

[54] Source: 05_BUNDLE 27_paper_6.pdf | Q#11 (ID: 6406531245462)

Question 11 :
6406531245462
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e3,390

[55] Source: 05_BUNDLE 27_paper_6.pdf | Q#12 (ID: 6406531245463)

Question 12 :
6406531245463
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[56] Source: 05_BUNDLE 27_paper_6.pdf | Q#13 (ID: 6406531245464)

Question 13 :
6406531245464
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,C,B,E

[57] Source: 05_BUNDLE 27_paper_7.pdf | Q#9 (ID: 6406531251598)

Question 9 : 6406531251598
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

<!-- page 99 -->

![image q0057 #1](../images/q0057/q0057_p099_01.png)


[58] Source: 05_BUNDLE 27_paper_7.pdf | Q#10 (ID: 6406531251599)

Question 10 :
6406531251599
Total Mark : 1.00 | Type : SA

In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

![image q0058 #1](../images/q0058/q0058_p099_01.png)


[59] Source: 05_BUNDLE 27_paper_7.pdf | Q#11 (ID: 6406531251600)

Question 11 :
6406531251600

<!-- page 100 -->

Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,434

[60] Source: 05_BUNDLE 27_paper_7.pdf | Q#12 (ID: 6406531251601)

Question 12 :
6406531251601
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[61] Source: 05_BUNDLE 27_paper_7.pdf | Q#13 (ID: 6406531251602)

Question 13 :
6406531251602
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[62] Source: 05_BUNDLE 27_paper_8.pdf | Q#9 (ID: 6406531251141)

Question 9 : 6406531251141
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
TSP Branch-and-Bound

<!-- page 101 -->

![image q0062 #1](../images/q0062/q0062_p101_01.png)


[63] Source: 05_BUNDLE 27_paper_8.pdf | Q#10 (ID: 6406531251142)

Question 10 :
6406531251142
Total Mark : 1.00 | Type : SA

In the given search problem, how many nodes were refined in order to discover
the optimal tour?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : ["7", "8"]

![image q0063 #2](../images/q0063/q0063_p101_02.png)


[64] Source: 05_BUNDLE 27_paper_8.pdf | Q#11 (ID: 6406531251143)

Question 11 :
6406531251143

<!-- page 102 -->

Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,434

[65] Source: 05_BUNDLE 27_paper_8.pdf | Q#12 (ID: 6406531251144)

Question 12 :
6406531251144
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[66] Source: 05_BUNDLE 27_paper_8.pdf | Q#13 (ID: 6406531251145)

Question 13 :
6406531251145
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[67] Source: 06_BUNDLE 21_paper_1.pdf | Q#9 (ID: 6406531041204)

Question 9 : 6406531041204
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities

are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
Each node in the search tree displays an edge (either XY or ~XY), a cost value, and
a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2). Use the reference
numbers to break ties. When required, enter the reference numbers in short
answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

<!-- page 103 -->

[68] Source: 06_BUNDLE 21_paper_1.pdf | Q#10 (ID: 6406531041205)

Question 10 :
6406531041205
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next three nodes
(2nd, 3rd and 4th node) refined by the TSP Branch-and-Bound algorithm. Enter
the nodes (node reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,b2,c3

[69] Source: 06_BUNDLE 21_paper_1.pdf | Q#11 (ID: 6406531041206)

Question 11 :
6406531041206
Total Mark : 1.00 | Type : SA

Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d1,230

[70] Source: 06_BUNDLE 21_paper_1.pdf | Q#12 (ID: 6406531041207)

Question 12 :
6406531041207
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[71] Source: 06_BUNDLE 21_paper_1.pdf | Q#13 (ID: 6406531041208)

Question 13 :
6406531041208
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.

Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,E,B,D

[72] Source: 06_BUNDLE 21_paper_2.pdf | Q#9 (ID: 6406531040780)

<!-- page 104 -->

Question 9 : 6406531040780
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
Each node in the search tree displays an edge (either XY or ~XY), a cost value, and
a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2). Use the reference
numbers to break ties. When required, enter the reference numbers in short
answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

![image q0072 #2](../images/q0072/q0072_p104_02.png)


[73] Source: 06_BUNDLE 21_paper_2.pdf | Q#10 (ID: 6406531040781)

Question 10 :
6406531040781
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next three nodes
(2nd, 3rd and 4th node) refined by the TSP Branch-and-Bound algorithm. Enter
the nodes (node reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,b2,c3

[74] Source: 06_BUNDLE 21_paper_2.pdf | Q#11 (ID: 6406531040782)

Question 11 :
6406531040782
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if

<!-- page 105 -->

it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d1,230

[75] Source: 06_BUNDLE 21_paper_2.pdf | Q#12 (ID: 6406531040783)

Question 12 :
6406531040783
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[76] Source: 06_BUNDLE 21_paper_2.pdf | Q#13 (ID: 6406531040784)

Question 13 :
6406531040784
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,E,B,D

[77] Source: 06_BUNDLE 21_paper_3.pdf | Q#9 (ID: 6406531045904)

Question 9 : 6406531045904
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
Each node in the search tree displays an edge (either XY or ~XY), a cost value, and
a unique reference number (a1, b1, b2, c1, c2, d1, d2). Use the reference numbers to
break ties. When required, enter the reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

<!-- page 106 -->

![image q0077 #2](../images/q0077/q0077_p106_02.png)


[78] Source: 06_BUNDLE 21_paper_3.pdf | Q#10 (ID: 6406531045905)

Question 10 :
6406531045905
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next three nodes
(2nd, 3rd and 4th node) refined by the TSP Branch-and-Bound algorithm. Enter
the nodes (node reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1

[79] Source: 06_BUNDLE 21_paper_3.pdf | Q#11 (ID: 6406531045906)

Question 11 :
6406531045906
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d1,162

[80] Source: 06_BUNDLE 21_paper_3.pdf | Q#12 (ID: 6406531045907)

Question 12 :
6406531045907
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

<!-- page 107 -->

Answer (Numeric):
Answer
Accepted Answer : 5

[81] Source: 06_BUNDLE 21_paper_3.pdf | Q#13 (ID: 6406531045908)

Question 13 :
6406531045908
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,B,C,E

[82] Source: 06_BUNDLE 21_paper_4.pdf | Q#9 (ID: 6406531045474)

Question 9 : 6406531045474
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
TSP Branch-and-Bound
The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities
are A, B, C, .... and so on. The Branch-and-Bound search tree at the time when the
algorithm has discovered the optimal tour is shown below.
Each node in the search tree displays an edge (either XY or ~XY), a cost value, and
a unique reference number (a1, b1, b2, c1, c2, d1, d2). Use the reference numbers to
break ties. When required, enter the reference numbers in short answers.
What information can you glean from the search tree? Answer the sub-questions
based on the information gleaned from the search tree.

![image q0082 #2](../images/q0082/q0082_p107_02.png)


[83] Source: 06_BUNDLE 21_paper_4.pdf | Q#10 (ID: 6406531045475)

<!-- page 108 -->

Question 10 :
6406531045475
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next three nodes
(2nd, 3rd and 4th node) refined by the TSP Branch-and-Bound algorithm. Enter
the nodes (node reference numbers) in the order they are refined.
Enter a comma separated list of node reference numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1

[84] Source: 06_BUNDLE 21_paper_4.pdf | Q#11 (ID: 6406531045476)

Question 11 :
6406531045476
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour.
Enter a node reference number followed by tour cost, separated by comma. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d1,162

[85] Source: 06_BUNDLE 21_paper_4.pdf | Q#12 (ID: 6406531045477)

Question 12 :
6406531045477
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[86] Source: 06_BUNDLE 21_paper_4.pdf | Q#13 (ID: 6406531045478)

Question 13 :
6406531045478
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour.
Enter a comma separated list of cities (city labels). NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,B,C,E

[87] Source: 07_BUNDLE 24_paper_1.pdf | Q#9 (ID: 640653904110)

Question 9 : 640653904110
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 109 -->

TSP Branch-and-Bound
TSP Branch-and-Bound

[88] Source: 07_BUNDLE 24_paper_1.pdf | Q#10 (ID: 640653904111)

Question 10 :
640653904111
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1,b2

![image q0088 #1](../images/q0088/q0088_p109_01.png)


[89] Source: 07_BUNDLE 24_paper_1.pdf | Q#11 (ID: 640653904112)

Question 11 :
640653904112
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e1,282

[90] Source: 07_BUNDLE 24_paper_1.pdf | Q#12 (ID: 640653904113)

Question 12 :
640653904113
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in

<!-- page 110 -->

the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[91] Source: 07_BUNDLE 24_paper_1.pdf | Q#13 (ID: 640653904114)

Question 13 :
640653904114
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[92] Source: 07_BUNDLE 24_paper_2.pdf | Q#9 (ID: 640653907210)

Question 9 : 640653907210
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown

below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2, d3, d4, e1,
e2). Use the reference numbers to break ties. When required, enter the reference
numbers in short answers. What information can you glean from the search tree?
Answer the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2, d3, d4, e1,
e2). Use the reference numbers to break ties. When required, enter the reference
numbers in short answers. What information can you glean from the search tree?
Answer the sub-questions based on the information gleaned from the search tree.

[93] Source: 07_BUNDLE 24_paper_2.pdf | Q#10 (ID: 640653907211)

Question 10 :
640653907211
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1,b2

<!-- page 111 -->

![image q0093 #1](../images/q0093/q0093_p111_01.png)


[94] Source: 07_BUNDLE 24_paper_2.pdf | Q#11 (ID: 640653907212)

Question 11 :
640653907212
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,244

[95] Source: 07_BUNDLE 24_paper_2.pdf | Q#12 (ID: 640653907213)

Question 12 :
640653907213
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[96] Source: 07_BUNDLE 24_paper_2.pdf | Q#13 (ID: 640653907214)

Question 13 :
640653907214
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):

<!-- page 112 -->

Answer
Accepted Answer : A,C,B,D,E

[97] Source: 07_BUNDLE 24_paper_3.pdf | Q#9 (ID: 640653906771)

Question 9 : 640653906771
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2, d3, d4, e1,
e2). Use the reference numbers to break ties. When required, enter the reference
numbers in short answers. What information can you glean from the search tree?
Answer the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, c3, c4, d1, d2, d3, d4, e1,
e2). Use the reference numbers to break ties. When required, enter the reference
numbers in short answers. What information can you glean from the search tree?
Answer the sub-questions based on the information gleaned from the search tree.

![image q0097 #2](../images/q0097/q0097_p112_02.png)


[98] Source: 07_BUNDLE 24_paper_3.pdf | Q#10 (ID: 640653906772)

Question 10 :
640653906772
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1,b2

<!-- page 113 -->

[99] Source: 07_BUNDLE 24_paper_3.pdf | Q#11 (ID: 640653906773)

Question 11 :
640653906773
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : d3,244

[100] Source: 07_BUNDLE 24_paper_3.pdf | Q#12 (ID: 640653906774)

Question 12 :
640653906774
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[101] Source: 07_BUNDLE 24_paper_3.pdf | Q#13 (ID: 640653906775)

Question 13 :
640653906775
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,B,D,E

[102] Source: 07_BUNDLE 24_paper_4.pdf | Q#9 (ID: 640653907768)

Question 9 : 640653907768
Total Mark : 0.00 | Type : COMPREHENSION

TSP Branch-and-Bound
TSP Branch-and-Bound

[103] Source: 07_BUNDLE 24_paper_4.pdf | Q#10 (ID: 640653907769)

Question 10 :
640653907769
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9

<!-- page 114 -->

Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,d1,b2

![image q0103 #1](../images/q0103/q0103_p114_01.png)


[104] Source: 07_BUNDLE 24_paper_4.pdf | Q#11 (ID: 640653907770)

Question 11 :
640653907770
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e1,282

[105] Source: 07_BUNDLE 24_paper_4.pdf | Q#12 (ID: 640653907771)

Question 12 :
640653907771
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[106] Source: 07_BUNDLE 24_paper_4.pdf | Q#13 (ID: 640653907772)

Question 13 :
640653907772
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the

<!-- page 115 -->

path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,X,Y
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,E,C

[107] Source: 08_BUNDLE 19_paper_1.pdf | Q#9 (ID: 640653815674)

Question 9 : 640653815674
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers

in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers
in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree. Based
on the above data, answer the given subquestions.

[108] Source: 08_BUNDLE 19_paper_1.pdf | Q#10 (ID: 640653815675)

Question 10 :
640653815675
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma

separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d1,d2

<!-- page 116 -->

![image q0108 #1](../images/q0108/q0108_p116_01.png)


[109] Source: 08_BUNDLE 19_paper_1.pdf | Q#11 (ID: 640653815676)

Question 11 :
640653815676
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e2,402

[110] Source: 08_BUNDLE 19_paper_1.pdf | Q#12 (ID: 640653815677)

Question 12 :
640653815677
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 6

[111] Source: 08_BUNDLE 19_paper_1.pdf | Q#13 (ID: 640653815678)

Question 13 :
640653815678
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 117 -->

Answer
Accepted Answer : A,C,B,E,D,F

[112] Source: 08_BUNDLE 19_paper_2.pdf | Q#9 (ID: 640653815281)

Question 9 : 640653815281
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers

in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers
in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree. Based
on the above data, answer the given subquestions.

[113] Source: 08_BUNDLE 19_paper_2.pdf | Q#10 (ID: 640653815282)

Question 10 :
640653815282
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma

separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d1,d2

<!-- page 118 -->

![image q0113 #2](../images/q0113/q0113_p118_02.png)


[114] Source: 08_BUNDLE 19_paper_2.pdf | Q#11 (ID: 640653815283)

Question 11 :
640653815283
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e2,402

[115] Source: 08_BUNDLE 19_paper_2.pdf | Q#12 (ID: 640653815284)

Question 12 :
640653815284
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 6

[116] Source: 08_BUNDLE 19_paper_2.pdf | Q#13 (ID: 640653815285)

Question 13 :
640653815285
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 119 -->

Answer
Accepted Answer : A,C,B,E,D,F

[117] Source: 08_BUNDLE 19_paper_3.pdf | Q#9 (ID: 640653821139)

Question 9 : 640653821139
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers

in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers
in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree. Based
on the above data, answer the given subquestions.

[118] Source: 08_BUNDLE 19_paper_3.pdf | Q#10 (ID: 640653821140)

Question 10 :
640653821140
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma

separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d1,d2

<!-- page 120 -->

![image q0118 #1](../images/q0118/q0118_p120_01.png)


[119] Source: 08_BUNDLE 19_paper_3.pdf | Q#11 (ID: 640653821141)

Question 11 :
640653821141
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e2,402

[120] Source: 08_BUNDLE 19_paper_3.pdf | Q#12 (ID: 640653821142)

Question 12 :
640653821142
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 6

[121] Source: 08_BUNDLE 19_paper_3.pdf | Q#13 (ID: 640653821143)

Question 13 :
640653821143
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 121 -->

Answer
Accepted Answer : A,C,B,E,D,F

[122] Source: 08_BUNDLE 19_paper_4.pdf | Q#9 (ID: 640653820758)

Question 9 : 640653820758
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers

in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, c1, c2, d1, d2, e1, e2, e3, e4). Use
the reference numbers to break ties. When required, enter the reference numbers
in short answers. What information can you glean from the search tree? Answer
the sub-questions based on the information gleaned from the search tree. Based
on the above data, answer the given subquestions.

[123] Source: 08_BUNDLE 19_paper_4.pdf | Q#10 (ID: 640653820759)

Question 10 :
640653820759
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma

separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d1,d2

<!-- page 122 -->

![image q0123 #1](../images/q0123/q0123_p122_01.png)


[124] Source: 08_BUNDLE 19_paper_4.pdf | Q#11 (ID: 640653820760)

Question 11 :
640653820760
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e2,402

[125] Source: 08_BUNDLE 19_paper_4.pdf | Q#12 (ID: 640653820761)

Question 12 :
640653820761
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 6

[126] Source: 08_BUNDLE 19_paper_4.pdf | Q#13 (ID: 640653820762)

Question 13 :
640653820762
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 123 -->

Answer
Accepted Answer : A,C,B,E,D,F

[127] Source: 09_BUNDLE 10_paper_1.pdf | Q#9 (ID: 640653701390)

Question 9 : 640653701390
Total Mark : 0.00 | Type : COMPREHENSION

TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[128] Source: 09_BUNDLE 10_paper_1.pdf | Q#10 (ID: 640653701391)

Question 10 :
640653701391
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,b2,c3

[129] Source: 09_BUNDLE 10_paper_1.pdf | Q#11 (ID: 640653701392)

Question 11 :
640653701392
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : f1,412

[130] Source: 09_BUNDLE 10_paper_1.pdf | Q#12 (ID: 640653701393)

Question 12 :
640653701393
Total Mark : 1.00 | Type : SA

<!-- page 124 -->

Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[131] Source: 09_BUNDLE 10_paper_1.pdf | Q#13 (ID: 640653701394)

Question 13 :
640653701394
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,C,E

[132] Source: 09_BUNDLE 10_paper_2.pdf | Q#9 (ID: 640653696516)

Question 9 : 640653696516
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the

reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[133] Source: 09_BUNDLE 10_paper_2.pdf | Q#10 (ID: 640653696517)

Question 10 :
640653696517
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,b2,c3

<!-- page 125 -->

![image q0133 #2](../images/q0133/q0133_p125_02.png)


[134] Source: 09_BUNDLE 10_paper_2.pdf | Q#11 (ID: 640653696518)

Question 11 :
640653696518
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : f1,412

[135] Source: 09_BUNDLE 10_paper_2.pdf | Q#12 (ID: 640653696519)

Question 12 :
640653696519
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[136] Source: 09_BUNDLE 10_paper_2.pdf | Q#13 (ID: 640653696520)

Question 13 :
640653696520
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 126 -->

Answer
Accepted Answer : A,B,D,C,E

[137] Source: 09_BUNDLE 10_paper_3.pdf | Q#9 (ID: 640653696111)

Question 9 : 640653696111
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the

reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[138] Source: 09_BUNDLE 10_paper_3.pdf | Q#10 (ID: 640653696112)

Question 10 :
640653696112
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,b2,c3

<!-- page 127 -->

![image q0138 #2](../images/q0138/q0138_p127_02.png)


[139] Source: 09_BUNDLE 10_paper_3.pdf | Q#11 (ID: 640653696113)

Question 11 :
640653696113
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : f1,412

[140] Source: 09_BUNDLE 10_paper_3.pdf | Q#12 (ID: 640653696114)

Question 12 :
640653696114
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[141] Source: 09_BUNDLE 10_paper_3.pdf | Q#13 (ID: 640653696115)

Question 13 :
640653696115
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 128 -->

Answer
Accepted Answer : A,B,D,C,E

[142] Source: 09_BUNDLE 10_paper_4.pdf | Q#9 (ID: 640653698864)

Question 9 : 640653698864
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the

reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[143] Source: 09_BUNDLE 10_paper_4.pdf | Q#10 (ID: 640653698865)

Question 10 :
640653698865
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,b2,c3

<!-- page 129 -->

![image q0143 #1](../images/q0143/q0143_p129_01.png)


[144] Source: 09_BUNDLE 10_paper_4.pdf | Q#11 (ID: 640653698866)

Question 11 :
640653698866
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : f1,412

[145] Source: 09_BUNDLE 10_paper_4.pdf | Q#12 (ID: 640653698867)

Question 12 :
640653698867
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[146] Source: 09_BUNDLE 10_paper_4.pdf | Q#13 (ID: 640653698868)

Question 13 :
640653698868
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 130 -->

Answer
Accepted Answer : A,B,D,C,E

[147] Source: 09_BUNDLE 10_paper_5.pdf | Q#9 (ID: 640653698471)

Question 9 : 640653698471
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the

reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[148] Source: 09_BUNDLE 10_paper_5.pdf | Q#10 (ID: 640653698472)

Question 10 :
640653698472
Total Mark : 1.00 | Type : SA

Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c2,b2,c3

<!-- page 131 -->

![image q0148 #1](../images/q0148/q0148_p131_01.png)


[149] Source: 09_BUNDLE 10_paper_5.pdf | Q#11 (ID: 640653698473)

Question 11 :
640653698473
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : f1,412

[150] Source: 09_BUNDLE 10_paper_5.pdf | Q#12 (ID: 640653698474)

Question 12 :
640653698474
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

Answer (Numeric):
Answer
Accepted Answer : 5

[151] Source: 09_BUNDLE 10_paper_5.pdf | Q#13 (ID: 640653698475)

Question 13 :
640653698475
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 132 -->

Answer
Accepted Answer : A,B,D,C,E

[152] Source: 09_BUNDLE 10_paper_6.pdf | Q#9 (ID: 640653699671)

Question 9 : 640653699671
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search

tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., E2, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., E2, …, f1, f2). Use the
reference numbers to break ties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

[153] Source: 09_BUNDLE 10_paper_6.pdf | Q#10 (ID: 640653699672)

Question 10 :
640653699672
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the

nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d2,c2

<!-- page 133 -->

![image q0153 #2](../images/q0153/q0153_p133_02.png)


[154] Source: 09_BUNDLE 10_paper_6.pdf | Q#11 (ID: 640653699673)

Question 11 :
640653699673
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e1,432

[155] Source: 09_BUNDLE 10_paper_6.pdf | Q#12 (ID: 640653699674)

Question 12 :
640653699674
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):

Answer
Accepted Answer : 6

[156] Source: 09_BUNDLE 10_paper_6.pdf | Q#13 (ID: 640653699675)

Question 13 :
640653699675
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):

<!-- page 134 -->

Answer
Accepted Answer : A,B,C,E,F,D

[157] Source: 09_BUNDLE 10_paper_7.pdf | Q#9 (ID: 640653699258)

Question 9 : 640653699258
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities are A, B, C,
.... and so on.
The Branch-and-Bound search tree at the time when the algorithm has discovered the optimal tour is shown below.
Each node in
the search tree displays an edge (either XY or ~XY), a cost value, and a unique reference number (a1, b1, b2, ..., c1,
..., d1, ..., E2, …, f1,
f2). Use the reference numbers to break ties. When required, enter the reference numbers in short answers. What
information can
you glean from the search tree? Answer the sub-questions based on the information gleaned from the search tree.
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities are A, B, C,
.... and so on.
The Branch-and-Bound search tree at the time when the algorithm has discovered the optimal tour is shown below.
Each node in
the search tree displays an edge (either XY or ~XY), a cost value, and a unique reference number (a1, b1, b2, ..., c1,
..., d1, ..., E2, …, f1,
f2). Use the reference numbers to break ties. When required, enter the reference numbers in short answers. What
information can
you glean from the search tree? Answer the sub-questions based on the information gleaned from the search tree.

![image q0157 #1](../images/q0157/q0157_p134_01.png)


[158] Source: 09_BUNDLE 10_paper_7.pdf | Q#10 (ID: 640653699259)

Question 10 : 640653699259
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to 5th node) that are refined by the
TSP Branch-
and-Bound algorithm. Enter the nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of
node reference numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,b9,c9,d9
Answer (Alphanumeric):

<!-- page 135 -->

Answer
Accepted Answer : b1,c1,d2,c2

![image q0158 #1](../images/q0158/q0158_p135_01.png)


[159] Source: 09_BUNDLE 10_paper_7.pdf | Q#11 (ID: 640653699260)

Question 11 : 640653699260
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour? Enter the node reference number
and the tour
cost in the text box, or enter NIL if it is not possible to determine the optimal tour. Enter a node reference number
followed by tour
cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e1,432

![image q0159 #1](../images/q0159/q0159_p135_01.png)


<!-- page 136 -->

[160] Source: 09_BUNDLE 10_paper_7.pdf | Q#12 (ID: 640653699261)

Question 12 : 640653699261
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in the text box, or enter NIL if it is not
possible to
determine the number of cities. Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer
format: 42
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0160 #1](../images/q0160/q0160_p136_01.png)


[161] Source: 09_BUNDLE 10_paper_7.pdf | Q#13 (ID: 640653699262)

Question 13 : 640653699262
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the path representation in the text box, or
enter NIL if
it is not possible to determine the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,C,E,F,D

<!-- page 137 -->

![image q0161 #1](../images/q0161/q0161_p137_01.png)


[162] Source: 10_BUNDLE 11_paper_1.pdf | Q#8 (ID: 640653614395)

Question 8 : 640653614395
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, e4). Use the
reference numbers to breakties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP
instance where the cities are A, B, C, .... and so on. The Branch-and-Bound search
tree at the time when the algorithm has discovered the optimal tour is shown
below. Each node in the search tree displays an edge (either XY or ~XY), a cost
value, and a unique reference number (a1, b1, b2, ..., c1, ..., d1, ..., e1, …, e4). Use the
reference numbers to breakties. When required, enter the reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

<!-- page 138 -->

![image q0162 #1](../images/q0162/q0162_p138_01.png)


[163] Source: 10_BUNDLE 11_paper_1.pdf | Q#9 (ID: 640653614396)

Question 9 :
640653614396
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP Branch-and-Bound algorithm. Enter the
nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of node reference numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,b2,c3,d3

[164] Source: 10_BUNDLE 11_paper_1.pdf | Q#10 (ID: 640653614397)

Question 10 :
640653614397
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour?
Enter the node reference number and the tour cost in the text box, or enter NIL if
it is not possible to determine the optimal tour. Enter a node reference number
followed by tour cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: a9,42

Answer (Alphanumeric):
Answer
Accepted Answer : e3,390

[165] Source: 10_BUNDLE 11_paper_1.pdf | Q#11 (ID: 640653614398)

Question 11 :
640653614398
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

<!-- page 139 -->

Answer (Numeric):
Answer
Accepted Answer : 5

[166] Source: 10_BUNDLE 11_paper_1.pdf | Q#12 (ID: 640653614399)

Question 12 :
640653614399
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,C,B,E

[167] Source: 10_BUNDLE 11_paper_2.pdf | Q#8 (ID: 640653614025)

Question 8 : 640653614025
Total Mark : 0.00 | Type : COMPREHENSION
TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities are A, B, C,
.... and so on.
The Branch-and-Bound search tree at the time when the algorithm has discovered the optimal tour is shown below.
Each node in
the search tree displays an edge (either XY or ~XY), a cost value, and a unique reference number (a1, b1, b2, ..., c1,
..., d1, ..., e1, …, e4).
Use the reference numbers to breakties. When required, enter the reference numbers in short answers. What
information can you
glean from the search tree? Answer the sub-questions based on the information gleaned from the search tree.

TSP Branch-and-Bound The TSP Branch-and-Bound algorithm is solving a TSP instance where the cities are A, B, C,
.... and so on.
The Branch-and-Bound search tree at the time when the algorithm has discovered the optimal tour is shown below.
Each node in
the search tree displays an edge (either XY or ~XY), a cost value, and a unique reference number (a1, b1, b2, ..., c1,
..., d1, ..., e1, …, e4).
Use the reference numbers to breakties. When required, enter the reference numbers in short answers. What
information can you
glean from the search tree? Answer the sub-questions based on the information gleaned from the search tree.

[168] Source: 10_BUNDLE 11_paper_2.pdf | Q#9 (ID: 640653614026)

Question 9 : 640653614026
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to 5th node) that are refined by the
TSP Branch-
and-Bound algorithm. Enter the nodes (node reference numbers) in the order they are refined. Enter a comma
separated list of
node reference numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,b2,c3,d3

<!-- page 140 -->

![image q0168 #1](../images/q0168/q0168_p140_01.png)


[169] Source: 10_BUNDLE 11_paper_2.pdf | Q#10 (ID: 640653614027)

Question 10 : 640653614027
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour and what is the cost of the optimal tour? Enter the node reference number
and the tour
cost in the text box, or enter NIL if it is not possible to determine the optimal tour. Enter a node reference number
followed by tour
cost, separated by comma. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: a9,42
Answer (Alphanumeric):
Answer
Accepted Answer : e3,390

![image q0169 #1](../images/q0169/q0169_p140_01.png)


[170] Source: 10_BUNDLE 11_paper_2.pdf | Q#11 (ID: 640653614028)

Question 11 : 640653614028
Total Mark : 1.00 | Type : SA

<!-- page 141 -->

Determine the number of cities in the TSP instance. Enter the number of cities in the text box, or enter NIL if it is not
possible to
determine the number of cities. Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer
format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

![image q0170 #1](../images/q0170/q0170_p141_01.png)


[171] Source: 10_BUNDLE 11_paper_2.pdf | Q#12 (ID: 640653614029)

Question 12 : 640653614029
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the path representation in the text box, or
enter NIL if
it is not possible to determine the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,C,B,E

<!-- page 142 -->

![image q0171 #1](../images/q0171/q0171_p142_01.png)


[172] Source: 11_BUNDLE 22_paper_1.pdf | Q#3 (ID: 640653565030)

Question 3 : 640653565030
Total Mark : 0.00 | Type : COMPREHENSION
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal
tour) is provided below. Each node in the search tree displays an edge (either XY
or ¬XY), a cost value, and a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2).
Use the reference numbers to break ties. When required, use reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.
TSP BnB
TSP BnB algorithm is solving a TSP instance where the cities are A, B, C, .... and so
on. The BnB search tree (at the point when the algorithm discovers the optimal

tour) is provided below. Each node in the search tree displays an edge (either XY
or ¬XY), a cost value, and a unique reference number (a1, b1, ..., c1, ..., d1, ..., e1, e2).
Use the reference numbers to break ties. When required, use reference numbers in
short answers. What information can you glean from the search tree? Answer the
sub-questions based on the information gleaned from the search tree.

<!-- page 143 -->

![image q0172 #1](../images/q0172/q0172_p143_01.png)


[173] Source: 11_BUNDLE 22_paper_1.pdf | Q#4 (ID: 640653565031)

Question 4 :
640653565031
Total Mark : 1.00 | Type : SA
Determine the number of cities in the TSP instance. Enter the number of cities in
the text box, or enter NIL if it is not possible to determine the number of cities.
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 5

[174] Source: 11_BUNDLE 22_paper_1.pdf | Q#5 (ID: 640653565032)

Question 5 :
640653565032
Total Mark : 1.00 | Type : SA
Let S0 (ref. no. a1) be the first node to be refined, identify the next 4 nodes (2nd to
5th node) that are refined by the TSP BnB algorithm. Enter the nodes (node
reference numbers) in the order they are refined. Enter a comma separated list of
node reference numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: a9,b9,c9,d9
Answer (Alphanumeric):
Answer
Accepted Answer : b1,c1,d2,b2

[175] Source: 11_BUNDLE 22_paper_1.pdf | Q#6 (ID: 640653565033)

Question 6 :
640653565033
Total Mark : 1.00 | Type : SA
Which node represents the optimal tour? Enter the node reference number in the
text box, or enter NIL if it is not possible to determine the optimal tour. Enter a
node reference number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: a9
Answer (Alphanumeric):
Answer

<!-- page 144 -->

Accepted Answer : d5

[176] Source: 11_BUNDLE 22_paper_1.pdf | Q#7 (ID: 640653565034)

Question 7 :
640653565034
Total Mark : 1.00 | Type : SA
What is the cost of the optimal tour? Enter the cost of the optimal tour in the text
box, or enter NIL if it is not possible to determine the optimal tour. Enter an
integer. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 42
Answer (Numeric):
Answer
Accepted Answer : 366

[177] Source: 11_BUNDLE 22_paper_1.pdf | Q#8 (ID: 640653565035)

Question 8 :
640653565035
Total Mark : 1.00 | Type : SA
Start from city A, what is the path representation of the optimal tour? Enter the
path representation in the text box, or enter NIL if it is not possible to determine
the optimal tour. Enter a comma separated list of cities (city labels). NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: A,B,C
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,D,C,E

![image q0177 #1](../images/q0177/q0177_p144_01.png)


<!-- page 145 -->

6. AND-OR Graphs & AO* Algorithm (139 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#11 (ID: 6406532280133)

Question 11 : 6406532280133
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR decomposition of
problem S into subproblems. The nodes are uniquely identified by labels (S, A, B,
C, …). Each node displays its heuristic cost, but primitive nodes (double border)
display the actual cost. Primitive nodes attain SOLVED status when their parent is
expanded, so primitive nodes are never expanded. The cost of each edge is 2
units. Tie-breaker 1: If several nodes have the same cost then break the tie using
node labels. Tie-breaker 2: For AND nodes, select the unsolved branch with the
highest cost.

Use AO* algorithm to solve S, then answer the given sub-questions.

![image q0001 #1](../images/q0001/q0001_p145_01.png)


[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#12 (ID: 6406532280134)

Question 12 :
6406532280134
Total Mark : 1.00 | Type : SA
For
each
node
expanded
by
AO*
algorithm,
determine
the
value
assigned/propagated to the start node S. Enter the values of S in the time order,
in the order it was updated. Enter a comma separated list of integers. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answers Case Sensitive
: No
Answer (Alphanumeric):

<!-- page 146 -->

Answer
Accepted Answer : 40,36,40,42

![image q0002 #3](../images/q0002/q0002_p146_03.png)


[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#13 (ID: 6406532280135)

Question 13 :
6406532280135
Total Mark : 1.00 | Type : MCQ

Did AO* return the optimal solution for the given problem?
OPTIONS :
Yes
No
Cannot be determined

![image q0003 #2](../images/q0003/q0003_p146_02.png)


[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#11 (ID: 6406532265733)

<!-- page 147 -->

Question 11 : 6406532265733
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR decomposition of
problem S into subproblems. The nodes are uniquely identified by labels (S, A, B,
C, …). Each node displays its heuristic cost, but primitive nodes (double border)
display the actual cost. Primitive nodes attain SOLVED status when their parent is
expanded, so primitive nodes are never expanded. The cost of each edge is 2
units. Tie-breaker 1: If several nodes have the same cost then break the tie using
node labels. Tie-breaker 2: For AND nodes, select the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

![image q0004 #3](../images/q0004/q0004_p147_03.png)


[5] Source: 01_BUNDLE 54_paper_2.pdf | Q#12 (ID: 6406532265734)

Question 12 :
6406532265734
Total Mark : 1.00 | Type : SA
For
each
node
expanded
by
AO*
algorithm,
determine
the
value
assigned/propagated to the start node S. Enter the values of S in the time order,
in the order it was updated. Enter a comma separated list of integers. NO SPACES,

TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answers Case Sensitive
: No
Answer (Alphanumeric):
Answer
Accepted Answer : 16,36,40,42

<!-- page 148 -->

![image q0005 #1](../images/q0005/q0005_p148_01.png)


[6] Source: 01_BUNDLE 54_paper_2.pdf | Q#13 (ID: 6406532265735)

Question 13 :
6406532265735
Total Mark : 1.00 | Type : MCQ
Did AO* return the optimal solution for the given problem?
OPTIONS :
Yes
No
Cannot be determined

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#17 (ID: 6406532126186)

Question 17 : 6406532126186
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR decomposition of
problem S into smaller problems. The nodes are uniquely identified by labels (S, A,
B, C, …). Each node shows the heuristic estimate of the cost of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.

A primitive node is added to the graph, with SOLVED status, when its parent is
expanded. And therefore, a primitive node is never expanded. The cost of each
edge is 2 units. Tie-breaker 1: If several nodes have the same cost then break the
tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved branch
with the highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[8] Source: 02_BUNDLE 44_paper_1.pdf | Q#18 (ID: 6406532126187)

Question 18 :
6406532126187
Total Mark : 1.00 | Type : SA
List the nodes expanded by AO* algorithm. List the nodes in the order they are
expanded. Observe that primitive nodes are not expanded. Enter a comma
separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer

<!-- page 149 -->

Accepted Answer : S,C,A,B,F

![image q0008 #3](../images/q0008/q0008_p149_03.png)


[9] Source: 02_BUNDLE 44_paper_1.pdf | Q#19 (ID: 6406532126188)

Question 19 :
6406532126188
Total Mark : 1.00 | Type : SA
For each node expanded by AO* algorithm, determine the value propagated to the
start node S. Enter the values of S as a list. Enter a comma separated list of
numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 12,42,17 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 16,18,22,24,28

[10] Source: 02_BUNDLE 44_paper_2.pdf | Q#17 (ID: 6406532136640)

Question 17 : 6406532136640
Total Mark : 0.00 | Type : COMPREHENSION

PROBLEM DECOMPOSITION The figure shows an AND-OR decomposition of
problem S into smaller problems. The nodes are uniquely identified by labels (S, A,
B, C, …). Each node shows the heuristic estimate of the cost of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
A primitive node is added to the graph, with SOLVED status, when its parent is
expanded. And therefore, a primitive node is never expanded. The cost of each
edge is 2 units. Tie-breaker 1: If several nodes have the same cost then break the
tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved branch
with the highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[11] Source: 02_BUNDLE 44_paper_2.pdf | Q#18 (ID: 6406532136641)

Question 18 :
6406532136641
Total Mark : 1.00 | Type : SA
List the nodes expanded by AO* algorithm. List the nodes in the order they are
expanded. Observe that primitive nodes are not expanded. Enter a comma

<!-- page 150 -->

separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: S,X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer

Accepted Answer : S,B,A,C,F

![image q0011 #1](../images/q0011/q0011_p150_01.png)


[12] Source: 02_BUNDLE 44_paper_2.pdf | Q#19 (ID: 6406532136642)

Question 19 :
6406532136642
Total Mark : 1.00 | Type : SA
For each node expanded by AO* algorithm, determine the value propagated to the
start node S. Enter the values of S as a list. Enter a comma separated list of
numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: 12,42,17 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 16,18,20,24,28

[13] Source: 03_BUNDLE 45_paper_1.pdf | Q#14 (ID: 6406531859411)

Question 14 : 6406531859411
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR decomposition of
problem S into smaller problems. The nodes are uniquely identified by labels (S, A,
B, C, …). Each node shows the heuristic estimate of the cost of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
A primitive node is added to the graph, with SOLVED status, when its parent is
expanded. And therefore, a primitive node is never expanded. The cost of each
edge is 2 units. Tie-breaker 1: If several nodes have the same cost then break the
tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved branch
with the highest cost.

Use AO* algorithm to solve S, then answer the sub-questions.

<!-- page 151 -->

![image q0013 #1](../images/q0013/q0013_p151_01.png)


[14] Source: 04_BUNDLE 32_paper_1.pdf | Q#20 (ID: 6406531433676)

Question 20 : 6406531433676
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

<!-- page 152 -->

![image q0014 #3](../images/q0014/q0014_p152_03.png)


[15] Source: 04_BUNDLE 32_paper_1.pdf | Q#22 (ID: 6406531433678)

Question 22 :
6406531433678
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. Enter the
value of S after each node is expanded.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 34,37,56

![image q0015 #3](../images/q0015/q0015_p152_03.png)


[16] Source: 04_BUNDLE 32_paper_2.pdf | Q#20 (ID: 6406531433249)

Question 20 : 6406531433249
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.

<!-- page 153 -->

The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

![image q0016 #2](../images/q0016/q0016_p153_02.png)


[17] Source: 04_BUNDLE 32_paper_2.pdf | Q#22 (ID: 6406531433251)

Question 22 :
6406531433251
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. Enter the
value of S after each node is expanded.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 34,37,56

<!-- page 154 -->

![image q0017 #2](../images/q0017/q0017_p154_02.png)


[18] Source: 04_BUNDLE 32_paper_3.pdf | Q#20 (ID: 6406531424243)

Question 20 : 6406531424243
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be decomposed into one or more smaller
problems. Nodes
are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of solving
that node.
Nodes shown in double lines are primitive nodes and their values are actual costs. Observe that a primitive node is
added to the

graph by its parent when the parent is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded
subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node labels. Tie-breaker 2: For AND
nodes, expand
the unsolved branch with the highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be decomposed into one or more smaller
problems. Nodes
are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of solving
that node.
Nodes shown in double lines are primitive nodes and their values are actual costs. Observe that a primitive node is
added to the
graph by its parent when the parent is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded
subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node labels. Tie-breaker 2: For AND
nodes, expand
the unsolved branch with the highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

<!-- page 155 -->

![image q0018 #2](../images/q0018/q0018_p155_02.png)


[19] Source: 04_BUNDLE 32_paper_3.pdf | Q#22 (ID: 6406531424245)

Question 22 : 6406531424245
Total Mark : 1.00 | Type : SA

Determine the value of the start node S after each node is expanded. Enter the value of S after each node is
expanded.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format:
12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 34,37,56

![image q0019 #3](../images/q0019/q0019_p155_03.png)


<!-- page 156 -->

![image q0019 #4](../images/q0019/q0019_p156_04.png)


[20] Source: 04_BUNDLE 32_paper_4.pdf | Q#20 (ID: 6406531423380)

Question 20 : 6406531423380
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

<!-- page 157 -->

![image q0020 #2](../images/q0020/q0020_p157_02.png)


[21] Source: 04_BUNDLE 32_paper_4.pdf | Q#22 (ID: 6406531423382)

Question 22 :
6406531423382
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. Enter the
value of S after each node is expanded.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 34,37,56

![image q0021 #2](../images/q0021/q0021_p157_02.png)


[22] Source: 05_BUNDLE 27_paper_1.pdf | Q#19 (ID: 6406531250064)

Question 19 : 6406531250064
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.

<!-- page 158 -->

The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the given subquestions.

[23] Source: 05_BUNDLE 27_paper_1.pdf | Q#20 (ID: 6406531250065)

Question 20 :
6406531250065
Total Mark : 1.00 | Type : SA

List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,D

![image q0023 #2](../images/q0023/q0023_p158_02.png)


[24] Source: 05_BUNDLE 27_paper_1.pdf | Q#21 (ID: 6406531250066)

<!-- page 159 -->

Question 21 :
6406531250066
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,32,38

[25] Source: 05_BUNDLE 27_paper_1.pdf | Q#22 (ID: 6406531250067)

Question 22 :
6406531250067
Total Mark : 1.00 | Type : SA
What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 17
Answer (Numeric):

Answer
Accepted Answer : 44

[26] Source: 05_BUNDLE 27_paper_2.pdf | Q#19 (ID: 6406531249590)

Question 19 : 6406531249590
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be decomposed into one or more smaller
problems. Nodes
are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of solving
that node.
Nodes shown in double lines are primitive nodes and their values are actual costs. Observe that a primitive node is
added to the
graph by its parent when the parent is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded
subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node labels. Tie-breaker 2: For AND
nodes, expand
the unsolved branch with the highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be decomposed into one or more smaller
problems. Nodes

are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of solving
that node.
Nodes shown in double lines are primitive nodes and their values are actual costs. Observe that a primitive node is
added to the
graph by its parent when the parent is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded
subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node labels. Tie-breaker 2: For AND
nodes, expand
the unsolved branch with the highest cost.

<!-- page 160 -->

Use AO* algorithm to solve S, then answer the given subquestions.

![image q0026 #1](../images/q0026/q0026_p160_01.png)


[27] Source: 05_BUNDLE 27_paper_2.pdf | Q#20 (ID: 6406531249591)

Question 20 : 6406531249591
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes in the order they are expanded.
Observe that
primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer
format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,D

[28] Source: 05_BUNDLE 27_paper_2.pdf | Q#21 (ID: 6406531249592)

Question 21 : 6406531249592
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are the values of S after the 1st, 2nd and
3rd nodes are
expanded, respectively? Enter the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format:
12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,32,38

[29] Source: 05_BUNDLE 27_paper_2.pdf | Q#22 (ID: 6406531249593)

Question 22 : 6406531249593
Total Mark : 1.00 | Type : SA
What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 17
Answer (Numeric):
Answer

<!-- page 161 -->

Accepted Answer : 44

[30] Source: 05_BUNDLE 27_paper_3.pdf | Q#19 (ID: 6406531250740)

Question 19 : 6406531250740
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

[31] Source: 05_BUNDLE 27_paper_3.pdf | Q#20 (ID: 6406531250741)

Question 20 :
6406531250741
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F

[32] Source: 05_BUNDLE 27_paper_3.pdf | Q#21 (ID: 6406531250742)

Question 21 :
6406531250742
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17

<!-- page 162 -->

Answer (Alphanumeric):
Answer
Accepted Answer : 30,26,38

[33] Source: 05_BUNDLE 27_paper_3.pdf | Q#22 (ID: 6406531250743)

Question 22 :
6406531250743
Total Mark : 1.00 | Type : SA

What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 44

[34] Source: 05_BUNDLE 27_paper_4.pdf | Q#19 (ID: 6406531250345)

Question 19 : 6406531250345
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

[35] Source: 05_BUNDLE 27_paper_4.pdf | Q#20 (ID: 6406531250346)

Question 20 :
6406531250346
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS

<!-- page 163 -->

OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F

[36] Source: 05_BUNDLE 27_paper_4.pdf | Q#21 (ID: 6406531250347)

Question 21 :
6406531250347
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,26,38

[37] Source: 05_BUNDLE 27_paper_4.pdf | Q#22 (ID: 6406531250348)

Question 22 :
6406531250348
Total Mark : 1.00 | Type : SA

What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 44

[38] Source: 05_BUNDLE 27_paper_5.pdf | Q#19 (ID: 6406531245876)

Question 19 : 6406531245876
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be

<!-- page 164 -->

expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the given subquestions.

[39] Source: 05_BUNDLE 27_paper_5.pdf | Q#20 (ID: 6406531245877)

Question 20 :
6406531245877
Total Mark : 1.00 | Type : SA

List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,D

![image q0039 #3](../images/q0039/q0039_p164_03.png)


[40] Source: 05_BUNDLE 27_paper_5.pdf | Q#21 (ID: 6406531245878)

Question 21 :
6406531245878
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,32,38

[41] Source: 05_BUNDLE 27_paper_5.pdf | Q#22 (ID: 6406531245879)

<!-- page 165 -->

Question 22 :
6406531245879
Total Mark : 1.00 | Type : SA
What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 17
Answer (Numeric):

Answer
Accepted Answer : 44

[42] Source: 05_BUNDLE 27_paper_6.pdf | Q#19 (ID: 6406531245470)

Question 19 : 6406531245470
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the given subquestions.

[43] Source: 05_BUNDLE 27_paper_6.pdf | Q#20 (ID: 6406531245471)

Question 20 :
6406531245471
Total Mark : 1.00 | Type : SA

List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,D

<!-- page 166 -->

![image q0043 #3](../images/q0043/q0043_p166_03.png)


[44] Source: 05_BUNDLE 27_paper_6.pdf | Q#21 (ID: 6406531245472)

Question 21 :
6406531245472
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,32,38

[45] Source: 05_BUNDLE 27_paper_6.pdf | Q#22 (ID: 6406531245473)

Question 22 :
6406531245473
Total Mark : 1.00 | Type : SA
What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 17
Answer (Numeric):

Answer
Accepted Answer : 44

[46] Source: 05_BUNDLE 27_paper_7.pdf | Q#19 (ID: 6406531251608)

Question 19 : 6406531251608
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

<!-- page 167 -->

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

[47] Source: 05_BUNDLE 27_paper_7.pdf | Q#20 (ID: 6406531251609)

Question 20 :
6406531251609
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F

[48] Source: 05_BUNDLE 27_paper_7.pdf | Q#21 (ID: 6406531251610)

Question 21 :
6406531251610
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,26,38

[49] Source: 05_BUNDLE 27_paper_7.pdf | Q#22 (ID: 6406531251611)

Question 22 :
6406531251611
Total Mark : 1.00 | Type : SA

What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):

<!-- page 168 -->

Answer
Accepted Answer : 44

[50] Source: 05_BUNDLE 27_paper_8.pdf | Q#19 (ID: 6406531251151)

Question 19 : 6406531251151
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.

PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
Use AO* algorithm to solve S, then answer the subquestions.

[51] Source: 05_BUNDLE 27_paper_8.pdf | Q#20 (ID: 6406531251152)

Question 20 :
6406531251152
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F

[52] Source: 05_BUNDLE 27_paper_8.pdf | Q#21 (ID: 6406531251153)

Question 21 :
6406531251153
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS

<!-- page 169 -->

OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 30,26,38

[53] Source: 05_BUNDLE 27_paper_8.pdf | Q#22 (ID: 6406531251154)

Question 22 :
6406531251154
Total Mark : 1.00 | Type : SA

What is the final value of the start node S computed by AO*?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 44

[54] Source: 06_BUNDLE 21_paper_1.pdf | Q#24 (ID: 6406531041214)

Question 24 : 6406531041214
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[55] Source: 06_BUNDLE 21_paper_1.pdf | Q#25 (ID: 6406531041215)

Question 25 :
6406531041215
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.

<!-- page 170 -->

Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,B

[56] Source: 06_BUNDLE 21_paper_1.pdf | Q#26 (ID: 6406531041216)

Question 26 :
6406531041216
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):

Answer
Accepted Answer : 16,22,24

[57] Source: 06_BUNDLE 21_paper_1.pdf | Q#27 (ID: 6406531041217)

Question 27 :
6406531041217
Total Mark : 1.00 | Type : SA
What is the final value of the start node S?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 30

[58] Source: 06_BUNDLE 21_paper_2.pdf | Q#24 (ID: 6406531040790)

Question 24 : 6406531040790
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

<!-- page 171 -->

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[59] Source: 06_BUNDLE 21_paper_2.pdf | Q#25 (ID: 6406531040791)

Question 25 :
6406531040791
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,B

[60] Source: 06_BUNDLE 21_paper_2.pdf | Q#26 (ID: 6406531040792)

Question 26 :
6406531040792
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 16,22,24

[61] Source: 06_BUNDLE 21_paper_2.pdf | Q#27 (ID: 6406531040793)

Question 27 :
6406531040793
Total Mark : 1.00 | Type : SA
What is the final value of the start node S?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 30

[62] Source: 06_BUNDLE 21_paper_3.pdf | Q#24 (ID: 6406531045914)

Question 24 : 6406531045914
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

<!-- page 172 -->

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[63] Source: 06_BUNDLE 21_paper_3.pdf | Q#25 (ID: 6406531045915)

Question 25 :
6406531045915
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

[64] Source: 06_BUNDLE 21_paper_3.pdf | Q#26 (ID: 6406531045916)

Question 26 :
6406531045916
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.
Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 16,22,24

[65] Source: 06_BUNDLE 21_paper_3.pdf | Q#27 (ID: 6406531045917)

Question 27 :
6406531045917
Total Mark : 1.00 | Type : SA

What is the final value of the start node S?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42

<!-- page 173 -->

Answer (Numeric):
Answer
Accepted Answer : 32

[66] Source: 06_BUNDLE 21_paper_4.pdf | Q#24 (ID: 6406531045484)

Question 24 : 6406531045484
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent

is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more smaller problems. Nodes are uniquely identified by
labels (S, A, B, C, ...). The number in each node is the heuristic estimate of the cost
of solving that node.
Nodes shown in double lines are primitive nodes and their values are actual costs.
Observe that a primitive node is added to the graph by its parent when the parent
is expanded, and the primitive node is labeled as SOLVED and it will not be
expanded subsequently.
The cost of each edge is 2 units.
Tie-breaker 1: If several nodes have the same cost then break the tie using node
labels. Tie-breaker 2: For AND nodes, select the unsolved branch having the
highest cost.
Use AO* algorithm to solve S, then answer the sub-questions.

[67] Source: 06_BUNDLE 21_paper_4.pdf | Q#25 (ID: 6406531045485)

Question 25 :
6406531045485
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

[68] Source: 06_BUNDLE 21_paper_4.pdf | Q#26 (ID: 6406531045486)

Question 26 :
6406531045486
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox.

<!-- page 174 -->

Enter a comma separated list of numbers. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 16,22,24

[69] Source: 06_BUNDLE 21_paper_4.pdf | Q#27 (ID: 6406531045487)

Question 27 :
6406531045487
Total Mark : 1.00 | Type : SA

What is the final value of the start node S?
Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 32

[70] Source: 07_BUNDLE 24_paper_1.pdf | Q#20 (ID: 640653904121)

Question 20 :
640653904121
Total Mark : 1.00 | Type : SA

List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C

![image q0070 #1](../images/q0070/q0070_p174_01.png)


[71] Source: 07_BUNDLE 24_paper_1.pdf | Q#21 (ID: 640653904122)

Question 21 :
640653904122
Total Mark : 1.00 | Type : SA

<!-- page 175 -->

Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,28,32

[72] Source: 07_BUNDLE 24_paper_1.pdf | Q#22 (ID: 640653904123)

Question 22 :
640653904123
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 56

[73] Source: 07_BUNDLE 24_paper_2.pdf | Q#19 (ID: 640653907220)

Question 19 : 640653907220
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …).The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch having the highest cost.
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …).The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are

primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch having the highest cost. Use AO* algorithm to solve S, then
answer the given sub-questions.

<!-- page 176 -->

![image q0073 #1](../images/q0073/q0073_p176_01.png)


[74] Source: 07_BUNDLE 24_paper_2.pdf | Q#20 (ID: 640653907221)

Question 20 :
640653907221
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

[75] Source: 07_BUNDLE 24_paper_2.pdf | Q#21 (ID: 640653907222)

Question 21 :
640653907222
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):

Answer
Accepted Answer : 12,28,36

[76] Source: 07_BUNDLE 24_paper_2.pdf | Q#22 (ID: 640653907223)

Question 22 :
640653907223
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 56

<!-- page 177 -->

[77] Source: 07_BUNDLE 24_paper_3.pdf | Q#19 (ID: 640653906781)

Question 19 : 640653906781
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …).The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch having the highest cost.
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …).The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are

primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch having the highest cost. Use AO* algorithm to solve S, then
answer the given sub-questions.

![image q0077 #3](../images/q0077/q0077_p177_03.png)


[78] Source: 07_BUNDLE 24_paper_3.pdf | Q#20 (ID: 640653906782)

Question 20 :
640653906782
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 178 -->

Accepted Answer : S,C,A

[79] Source: 07_BUNDLE 24_paper_3.pdf | Q#21 (ID: 640653906783)

Question 21 :
640653906783
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):

Answer
Accepted Answer : 12,28,36

[80] Source: 07_BUNDLE 24_paper_3.pdf | Q#22 (ID: 640653906784)

Question 22 :
640653906784
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 56

[81] Source: 07_BUNDLE 24_paper_4.pdf | Q#20 (ID: 640653907779)

Question 20 :
640653907779
Total Mark : 1.00 | Type : SA

List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C

<!-- page 179 -->

![image q0081 #1](../images/q0081/q0081_p179_01.png)


[82] Source: 07_BUNDLE 24_paper_4.pdf | Q#21 (ID: 640653907780)

Question 21 :
640653907780
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,28,32

[83] Source: 07_BUNDLE 24_paper_4.pdf | Q#22 (ID: 640653907781)

Question 22 :
640653907781
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer

Accepted Answer : 56

[84] Source: 08_BUNDLE 19_paper_1.pdf | Q#19 (ID: 640653815684)

Question 19 : 640653815684
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then

<!-- page 180 -->

break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost. Use AO* algorithm to solve S, then answer
the sub-questions.

[85] Source: 08_BUNDLE 19_paper_1.pdf | Q#20 (ID: 640653815685)

Question 20 :
640653815685
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B

![image q0085 #1](../images/q0085/q0085_p180_01.png)


[86] Source: 08_BUNDLE 19_paper_1.pdf | Q#21 (ID: 640653815686)

Question 21 :
640653815686
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO

<!-- page 181 -->

SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,32,24

[87] Source: 08_BUNDLE 19_paper_1.pdf | Q#22 (ID: 640653815687)

Question 22 :
640653815687
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 38

[88] Source: 08_BUNDLE 19_paper_2.pdf | Q#19 (ID: 640653815291)

Question 19 : 640653815291
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost. Use AO* algorithm to solve S, then answer
the sub-questions.

[89] Source: 08_BUNDLE 19_paper_2.pdf | Q#20 (ID: 640653815292)

Question 20 :
640653815292
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B

<!-- page 182 -->

![image q0089 #1](../images/q0089/q0089_p182_01.png)


[90] Source: 08_BUNDLE 19_paper_2.pdf | Q#21 (ID: 640653815293)

Question 21 :
640653815293
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,32,24

[91] Source: 08_BUNDLE 19_paper_2.pdf | Q#22 (ID: 640653815294)

Question 22 :
640653815294
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 38

[92] Source: 08_BUNDLE 19_paper_3.pdf | Q#19 (ID: 640653821149)

Question 19 : 640653821149
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the

<!-- page 183 -->

unsolved branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost. Use AO* algorithm to solve S, then answer
the sub-questions.

[93] Source: 08_BUNDLE 19_paper_3.pdf | Q#20 (ID: 640653821150)

Question 20 :
640653821150
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B

![image q0093 #2](../images/q0093/q0093_p183_02.png)


[94] Source: 08_BUNDLE 19_paper_3.pdf | Q#21 (ID: 640653821151)

Question 21 :
640653821151
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer

<!-- page 184 -->

format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,32,24

[95] Source: 08_BUNDLE 19_paper_3.pdf | Q#22 (ID: 640653821152)

Question 22 :
640653821152
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 38

[96] Source: 08_BUNDLE 19_paper_4.pdf | Q#19 (ID: 640653820768)

Question 19 : 640653820768
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 2 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, select the
unsolved branch with the highest cost. Use AO* algorithm to solve S, then answer
the sub-questions.

[97] Source: 08_BUNDLE 19_paper_4.pdf | Q#20 (ID: 640653820769)

Question 20 :
640653820769
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,A,B

<!-- page 185 -->

![image q0097 #3](../images/q0097/q0097_p185_03.png)


[98] Source: 08_BUNDLE 19_paper_4.pdf | Q#21 (ID: 640653820770)

Question 21 :
640653820770
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 22,32,24

[99] Source: 08_BUNDLE 19_paper_4.pdf | Q#22 (ID: 640653820771)

Question 22 :
640653820771
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 38

[100] Source: 09_BUNDLE 10_paper_1.pdf | Q#19 (ID: 640653701400)

Question 19 : 640653701400
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved

<!-- page 186 -->

branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[101] Source: 09_BUNDLE 10_paper_1.pdf | Q#20 (ID: 640653701401)

Question 20 :
640653701401
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

![image q0101 #2](../images/q0101/q0101_p186_02.png)


[102] Source: 09_BUNDLE 10_paper_1.pdf | Q#21 (ID: 640653701402)

Question 21 :
640653701402
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer

<!-- page 187 -->

format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 19,21,22

[103] Source: 09_BUNDLE 10_paper_1.pdf | Q#22 (ID: 640653701403)

Question 22 :
640653701403
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 20

[104] Source: 09_BUNDLE 10_paper_2.pdf | Q#19 (ID: 640653696526)

Question 19 : 640653696526
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[105] Source: 09_BUNDLE 10_paper_2.pdf | Q#20 (ID: 640653696527)

Question 20 :
640653696527
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

<!-- page 188 -->

![image q0105 #2](../images/q0105/q0105_p188_02.png)


[106] Source: 09_BUNDLE 10_paper_2.pdf | Q#21 (ID: 640653696528)

Question 21 :
640653696528
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 19,21,22

[107] Source: 09_BUNDLE 10_paper_2.pdf | Q#22 (ID: 640653696529)

Question 22 :
640653696529
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 20

[108] Source: 09_BUNDLE 10_paper_3.pdf | Q#19 (ID: 640653696121)

Question 19 : 640653696121
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved

<!-- page 189 -->

branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[109] Source: 09_BUNDLE 10_paper_3.pdf | Q#20 (ID: 640653696122)

Question 20 :
640653696122
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

![image q0109 #2](../images/q0109/q0109_p189_02.png)


[110] Source: 09_BUNDLE 10_paper_3.pdf | Q#21 (ID: 640653696123)

Question 21 :
640653696123
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer

<!-- page 190 -->

format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 19,21,22

[111] Source: 09_BUNDLE 10_paper_3.pdf | Q#22 (ID: 640653696124)

Question 22 :
640653696124
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 20

[112] Source: 09_BUNDLE 10_paper_4.pdf | Q#19 (ID: 640653698874)

Question 19 : 640653698874
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[113] Source: 09_BUNDLE 10_paper_4.pdf | Q#20 (ID: 640653698875)

Question 20 :
640653698875
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

<!-- page 191 -->

![image q0113 #3](../images/q0113/q0113_p191_03.png)


[114] Source: 09_BUNDLE 10_paper_4.pdf | Q#21 (ID: 640653698876)

Question 21 :
640653698876
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 19,21,22

[115] Source: 09_BUNDLE 10_paper_4.pdf | Q#22 (ID: 640653698877)

Question 22 :
640653698877
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 20

[116] Source: 09_BUNDLE 10_paper_5.pdf | Q#19 (ID: 640653698481)

Question 19 : 640653698481
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved

<!-- page 192 -->

branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[117] Source: 09_BUNDLE 10_paper_5.pdf | Q#20 (ID: 640653698482)

Question 20 :
640653698482
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

![image q0117 #2](../images/q0117/q0117_p192_02.png)


[118] Source: 09_BUNDLE 10_paper_5.pdf | Q#21 (ID: 640653698483)

Question 21 :
640653698483
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer

<!-- page 193 -->

format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 19,21,22

[119] Source: 09_BUNDLE 10_paper_5.pdf | Q#22 (ID: 640653698484)

Question 22 :
640653698484
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 20

[120] Source: 09_BUNDLE 10_paper_6.pdf | Q#19 (ID: 640653699681)

Question 19 : 640653699681
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 1 unit. Tie-breaker 1: If several nodes have the same cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved
branch with the highest cost. Use AO* algorithm to solve S, then answer the given
subquestions.

[121] Source: 09_BUNDLE 10_paper_6.pdf | Q#20 (ID: 640653699682)

Question 20 :
640653699682
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

<!-- page 194 -->

![image q0121 #2](../images/q0121/q0121_p194_02.png)


[122] Source: 09_BUNDLE 10_paper_6.pdf | Q#21 (ID: 640653699683)

Question 21 :
640653699683
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 13,16,13

[123] Source: 09_BUNDLE 10_paper_6.pdf | Q#22 (ID: 640653699684)

Question 22 :
640653699684
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 18

[124] Source: 09_BUNDLE 10_paper_7.pdf | Q#19 (ID: 640653699268)

Question 19 : 640653699268
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or
more smaller problems. Nodes are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the
cost of solving that node. Nodes shown in double lines are primitive nodes and their values are actual costs. Observe
that a
primitive node is added to the graph by its parent when the parent is expanded, and the primitive node is labeled as
SOLVED and it
will not be expanded subsequently. The cost of each edge is 1 unit. Tie-breaker 1: If several nodes have the same

<!-- page 195 -->

cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved branch with the highest cost.
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or
more smaller problems. Nodes are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the
cost of solving that node. Nodes shown in double lines are primitive nodes and their values are actual costs. Observe
that a
primitive node is added to the graph by its parent when the parent is expanded, and the primitive node is labeled as
SOLVED and it
will not be expanded subsequently. The cost of each edge is 1 unit. Tie-breaker 1: If several nodes have the same
cost then break
the tie using node labels. Tie-breaker 2: For AND nodes, select the unsolved branch with the highest cost. Use AO*
algorithm to
solve S, then answer the given subquestions.

![image q0124 #1](../images/q0124/q0124_p195_01.png)


[125] Source: 09_BUNDLE 10_paper_7.pdf | Q#20 (ID: 640653699269)

Question 20 : 640653699269
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes in the order they are expanded.
Observe that
primitive nodes are not expanded. Enter a comma separated list of node labels. NO SPACES, TABS, DOTS,
BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,A

<!-- page 196 -->

![image q0125 #2](../images/q0125/q0125_p196_02.png)


[126] Source: 09_BUNDLE 10_paper_7.pdf | Q#21 (ID: 640653699270)

Question 21 : 640653699270
Total Mark : 1.00 | Type : SA

Determine the value of the start node S after each node is expanded. What are the values of S after the 1st, 2nd and
3rd nodes are
expanded, respectively? Enter the 3 values in the textbox. Enter a comma separated list of numbers. NO SPACES,
TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 13,16,13

![image q0126 #2](../images/q0126/q0126_p196_02.png)


[127] Source: 09_BUNDLE 10_paper_7.pdf | Q#22 (ID: 640653699271)

Question 22 : 640653699271
Total Mark : 1.00 | Type : SA

<!-- page 197 -->

What is the final value of the start node S? Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS.
Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 18

![image q0127 #1](../images/q0127/q0127_p197_01.png)


[128] Source: 10_BUNDLE 11_paper_1.pdf | Q#18 (ID: 640653614405)

Question 18 : 640653614405
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 10 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, expand the
unsolved branch with the highest cost.

PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how
a problem S can be decomposed into one or more smaller problems. Nodes are
uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the cost of solving that node. Nodes shown in double lines are
primitive nodes and their values are actual costs. Observe that a primitive node is
added to the graph by its parent when the parent is expanded, and the primitive
node is labeled as SOLVED and it will not be expanded subsequently. The cost of
each edge is 10 units. Tie-breaker 1: If several nodes have the same cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, expand the
unsolved branch with the highest cost. Use AO* algorithm to solve S, then answer
the subquestions.

[129] Source: 10_BUNDLE 11_paper_1.pdf | Q#19 (ID: 640653614406)

<!-- page 198 -->

Question 19 :
640653614406
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.
Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):

Answer
Accepted Answer : S,A,C

![image q0129 #2](../images/q0129/q0129_p198_02.png)


[130] Source: 10_BUNDLE 11_paper_1.pdf | Q#20 (ID: 640653614407)

Question 20 :
640653614407
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are
the values of S after the 1st, 2nd and 3rd nodes are expanded, respectively? Enter
the 3 values in the textbox. Enter a comma separated list of numbers. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 50,60,70

[131] Source: 10_BUNDLE 11_paper_1.pdf | Q#21 (ID: 640653614408)

Question 21 :
640653614408
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 90

[132] Source: 10_BUNDLE 11_paper_2.pdf | Q#18 (ID: 640653614035)

<!-- page 199 -->

Question 18 : 640653614035
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or
more smaller problems. Nodes are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the

cost of solving that node. Nodes shown in double lines are primitive nodes and their values are actual costs. Observe
that a
primitive node is added to the graph by its parent when the parent is expanded, and the primitive node is labeled as
SOLVED and it
will not be expanded subsequently. The cost of each edge is 10 units. Tie-breaker 1: If several nodes have the same
cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the highest cost.
PROBLEM DECOMPOSITION The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or
more smaller problems. Nodes are uniquely identified by labels (S, A, B, …). The number in each node is the heuristic
estimate of the
cost of solving that node. Nodes shown in double lines are primitive nodes and their values are actual costs. Observe
that a
primitive node is added to the graph by its parent when the parent is expanded, and the primitive node is labeled as
SOLVED and it
will not be expanded subsequently. The cost of each edge is 10 units. Tie-breaker 1: If several nodes have the same
cost then
break the tie using node labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the highest cost.
Use AO*
algorithm to solve S, then answer the subquestions.

[133] Source: 10_BUNDLE 11_paper_2.pdf | Q#19 (ID: 640653614036)

Question 19 : 640653614036
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes in the order they are expanded.
Observe that
primitive nodes are not expanded. Enter a comma separated list of node labels. NO SPACES, TABS, DOTS,
BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,C

<!-- page 200 -->

![image q0133 #3](../images/q0133/q0133_p200_03.png)


[134] Source: 10_BUNDLE 11_paper_2.pdf | Q#20 (ID: 640653614037)

Question 20 : 640653614037
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node is expanded. What are the values of S after the 1st, 2nd and
3rd nodes are
expanded, respectively? Enter the 3 values in the textbox. Enter a comma separated list of numbers. NO SPACES,
TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 50,60,70

![image q0134 #2](../images/q0134/q0134_p200_02.png)


[135] Source: 10_BUNDLE 11_paper_2.pdf | Q#21 (ID: 640653614038)

Question 21 : 640653614038
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS, DOTS, BRACKETS OR

<!-- page 201 -->

EXTRANEOUS CHARACTERS.
Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 90

![image q0135 #1](../images/q0135/q0135_p201_01.png)


![image q0135 #2](../images/q0135/q0135_p201_02.png)


[136] Source: 11_BUNDLE 22_paper_1.pdf | Q#18 (ID: 640653565045)

Question 18 : 640653565045
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more simpler problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node. Nodes shown in double lines are primitive nodes and their
values are actual costs. Observe that a primitive node is added to the graph by its
parent when the parent is expanded, and the primitive node is labeled as SOLVED

<!-- page 202 -->

and it will not be expanded subsequently. The cost of each edge is 2 units. Tie-
breaker 1: For nodes with the same cost, expand in the ascending order of node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost.
PROBLEM DECOMPOSITION
The figure shows an AND-OR graph that depicts how a problem S can be
decomposed into one or more simpler problems. Nodes are uniquely identified by
labels (S, A, B, …). The number in each node is the heuristic estimate of the cost of
solving that node. Nodes shown in double lines are primitive nodes and their
values are actual costs. Observe that a primitive node is added to the graph by its
parent when the parent is expanded, and the primitive node is labeled as SOLVED
and it will not be expanded subsequently. The cost of each edge is 2 units. Tie-
breaker 1: For nodes with the same cost, expand in the ascending order of node
labels. Tie-breaker 2: For AND nodes, expand the unsolved branch with the
highest cost. Use AO* algorithm to solve S, then answer the given subquestions.

[137] Source: 11_BUNDLE 22_paper_1.pdf | Q#19 (ID: 640653565046)

Question 19 :
640653565046
Total Mark : 1.00 | Type : SA
List the first three nodes (including S) expanded by AO* algorithm. List the nodes
in the order they are expanded. Observe that primitive nodes are not expanded.

Enter a comma separated list of node labels. NO SPACES, TABS, DOTS, BRACKETS
OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,F

![image q0137 #2](../images/q0137/q0137_p202_02.png)


[138] Source: 11_BUNDLE 22_paper_1.pdf | Q#20 (ID: 640653565047)

Question 20 :
640653565047
Total Mark : 1.00 | Type : SA
Determine the value of the start node S after each node expansion. Ignore the

<!-- page 203 -->

initial value of S and list the first three values of S computed from the first three
node expansions. Enter a comma separated list of numbers. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 12,42,17
Answer (Alphanumeric):
Answer
Accepted Answer : 36,28,30

[139] Source: 11_BUNDLE 22_paper_1.pdf | Q#21 (ID: 640653565048)

Question 21 :
640653565048
Total Mark : 1.00 | Type : SA
What is the final value of the start node S? Enter a number. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 42
Answer (Numeric):
Answer
Accepted Answer : 32

<!-- page 204 -->

7. Adversarial Search: Minimax & Alpha-Beta Pruning (57 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#8 (ID: 6406532280130)

Question 8 : 6406532280130
Total Mark : 1.00 | Type : SA
GAMES Consider any k-ply game tree having MAX as root, where k is an ODD
number, and each player having exactly 2 moves at all levels except the leaf level,
and the evals of the leaf nodes (from left to right) form a sequence starting from
zero, incremented by 1. The minimax value is __________ . Give a precise and
concise answer. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : (2^(k+1)-1)/3

[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#8 (ID: 6406532265730)

Question 8 : 6406532265730
Total Mark : 1.00 | Type : SA
GAMES Consider any k-ply game tree having MAX as root, where k is an EVEN
number, and each player having exactly 2 moves at all levels except the leaf level,
and the evals of the leaf nodes (from left to right) form a sequence starting from
zero, incremented by 1. The minimax value is __________ . Give a precise and
concise answer. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2((2^k)-1)/3

![image q0002 #4](../images/q0002/q0002_p204_04.png)


[3] Source: 02_BUNDLE 44_paper_1.pdf | Q#9 (ID: 6406532126178)

Question 9 : 6406532126178
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: ALPHA-BETA Consider a game tree with the root node as MAX, where an
arbitrary path from the root reaches the subtree shown in the figure.

Each leaf node A to D takes a UNIQUE EVAL VALUE from the set {1, 2, 3, 4}. Alpha-
Beta algorithm is entering the subtree with alpha=1 and beta=3; find an optimal
eval assignment (for nodes A to D) that maximizes the number of leaves pruned;

<!-- page 205 -->

find the minimax value, the type of cuts and the leaves pruned for that
assignment. Based on the above data, answer the given subquestions.

[4] Source: 02_BUNDLE 44_paper_1.pdf | Q#11 (ID: 6406532126180)

Question 11 :
6406532126180
Total Mark : 1.00 | Type : SA
The minimax value of the subtree for the optimal eval assignment is __________ .
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS.
Answer (Numeric):
Answer
Accepted Answer : 3

[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#12 (ID: 6406532126181)

Question 12 :
6406532126181
Total Mark : 1.00 | Type : SA
Enter the number of alpha-cuts followed by the number of beta-cuts as a comma
separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 1,2 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 0,2

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#13 (ID: 6406532126182)

Question 13 :
6406532126182
Total Mark : 1.00 | Type : SA
Enter the label of leaf nodes pruned by Alpha-Beta algorithm, or enter NIL if no
leaves were pruned. Enter a comma separated list of labels (A to D), or enter NIL.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: W,X,Y,Z Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : B,D

[7] Source: 02_BUNDLE 44_paper_2.pdf | Q#9 (ID: 6406532136632)

Question 9 : 6406532136632
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: ALPHA-BETA Consider a game tree with the root node as MAX, where an
arbitrary path from the root reaches the subtree shown in the figure.

Each leaf node A to D takes a UNIQUE EVAL VALUE from the set {1, 2, 3, 4}. Alpha-
Beta algorithm is entering the subtree with alpha=2 and beta=4; find an optimal
eval assignment (for nodes A to D) that maximizes the number of leaves pruned;
find the minimax value, the type of cuts and the leaves pruned for that
assignment. Based on the above data, answer the given subquestions.

[8] Source: 02_BUNDLE 44_paper_2.pdf | Q#11 (ID: 6406532136634)

Question 11 :
6406532136634
Total Mark : 1.00 | Type : SA

<!-- page 206 -->

The minimax value of the subtree for the optimal eval assignment is __________ .
Enter an integer. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS.
Answer (Numeric):
Answer
Accepted Answer : 2

[9] Source: 02_BUNDLE 44_paper_2.pdf | Q#12 (ID: 6406532136635)

Question 12 :
6406532136635
Total Mark : 1.00 | Type : SA
Enter the number of alpha-cuts followed by the number of beta-cuts as a comma
separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 1,2 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2,0

[10] Source: 02_BUNDLE 44_paper_2.pdf | Q#13 (ID: 6406532136636)

Question 13 :
6406532136636
Total Mark : 1.00 | Type : SA
Enter the label of leaf nodes pruned by Alpha-Beta algorithm, or enter NIL if no
leaves were pruned. Enter a comma separated list of labels (A to D), or enter NIL.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: W,X,Y,Z Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : B,D

[11] Source: 03_BUNDLE 45_paper_1.pdf | Q#8 (ID: 6406531859405)

Question 8 : 6406531859405
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: ALPHA-BETA Consider a game tree with the root node as MAX. Alpha-
Beta algorithm is in mid-flight currently processing a path from the root to a node
labeled N. The snapshot of evals of nodes along the current path is: 2, 14, 4, 10, N.
Where evals are restricted to EVEN NUMBERS greater than zero and less than 15.
Based on the above data, answer the given subquestions.

[12] Source: 03_BUNDLE 45_paper_1.pdf | Q#9 (ID: 6406531859406)

Question 9 :
6406531859406
Total Mark : 1.00 | Type : SA
Determine the eval of node N that will induce a cutoff to prune its siblings. Enter
an even number. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: 16
Answer (Numeric):
Answer
Accepted Answer : 2

[13] Source: 03_BUNDLE 45_paper_1.pdf | Q#10 (ID: 6406531859407)

Question 10 :
6406531859407

<!-- page 207 -->

Total Mark : 1.00 | Type : MCQ
What type of cut-off is induced by the eval selected for N?
OPTIONS :
Alpha Cutoff
Beta Cutoff
Alpha-Beta Cutoff
None of these

![image q0013 #2](../images/q0013/q0013_p207_02.png)


[14] Source: 04_BUNDLE 32_paper_1.pdf | Q#15 (ID: 6406531433671)

Question 15 : 6406531433671
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.

GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[15] Source: 04_BUNDLE 32_paper_1.pdf | Q#18 (ID: 6406531433674)

Question 18 :
6406531433674
Total Mark : 1.00 | Type : SA
List the leaf nodes inspected by Alpha-Beta algorithm.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

<!-- page 208 -->

Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

[16] Source: 04_BUNDLE 32_paper_2.pdf | Q#15 (ID: 6406531433244)

Question 15 : 6406531433244
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.

GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[17] Source: 04_BUNDLE 32_paper_2.pdf | Q#18 (ID: 6406531433247)

Question 18 :
6406531433247
Total Mark : 1.00 | Type : SA
List the leaf nodes inspected by Alpha-Beta algorithm.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

[18] Source: 04_BUNDLE 32_paper_3.pdf | Q#15 (ID: 6406531424238)

Question 15 : 6406531424238
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes. The leaf nodes are labeled from A to
K. Use these
labels to enter a leaf node or a list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie persists then select the leftmost of
the deepest
nodes to break the tie.
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes. The leaf nodes are labeled from A to
K. Use these
labels to enter a leaf node or a list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie persists then select the leftmost of
the deepest
nodes to break the tie.
Based on the above data, answer the given subquestions.

<!-- page 209 -->

![image q0018 #3](../images/q0018/q0018_p209_03.png)


[19] Source: 04_BUNDLE 32_paper_3.pdf | Q#18 (ID: 6406531424241)

Question 18 : 6406531424241
Total Mark : 1.00 | Type : SA
List the leaf nodes inspected by Alpha-Beta algorithm.
Enter a comma separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

![image q0019 #5](../images/q0019/q0019_p209_05.png)


[20] Source: 04_BUNDLE 32_paper_4.pdf | Q#15 (ID: 6406531423375)

Question 15 : 6406531423375
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.

<!-- page 210 -->

GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to K. Use these labels to enter a leaf node or a
list of leaf nodes in short answers (textbox).
Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[21] Source: 04_BUNDLE 32_paper_4.pdf | Q#18 (ID: 6406531423378)

Question 18 :
6406531423378
Total Mark : 1.00 | Type : SA
List the leaf nodes inspected by Alpha-Beta algorithm.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

[22] Source: 05_BUNDLE 27_paper_1.pdf | Q#17 (ID: 6406531250062)

Question 17 :
6406531250062
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[23] Source: 05_BUNDLE 27_paper_2.pdf | Q#17 (ID: 6406531249588)

Question 17 : 6406531249588
Total Mark : 1.00 | Type : SA

List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

<!-- page 211 -->

![image q0023 #3](../images/q0023/q0023_p211_03.png)


[24] Source: 05_BUNDLE 27_paper_3.pdf | Q#17 (ID: 6406531250738)

Question 17 :
6406531250738
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[25] Source: 05_BUNDLE 27_paper_4.pdf | Q#17 (ID: 6406531250343)

Question 17 :
6406531250343
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[26] Source: 05_BUNDLE 27_paper_5.pdf | Q#17 (ID: 6406531245874)

Question 17 :
6406531245874
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[27] Source: 05_BUNDLE 27_paper_6.pdf | Q#17 (ID: 6406531245468)

<!-- page 212 -->

Question 17 :
6406531245468
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[28] Source: 05_BUNDLE 27_paper_7.pdf | Q#17 (ID: 6406531251606)

Question 17 :
6406531251606
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[29] Source: 05_BUNDLE 27_paper_8.pdf | Q#17 (ID: 6406531251149)

Question 17 :
6406531251149
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[30] Source: 06_BUNDLE 21_paper_1.pdf | Q#14 (ID: 6406531041209)

Question 14 : 6406531041209
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
Based on the above data, answer the given subquestions.

[31] Source: 06_BUNDLE 21_paper_2.pdf | Q#14 (ID: 6406531040785)

Question 14 : 6406531040785
Total Mark : 0.00 | Type : COMPREHENSION
GAMES

The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
Based on the above data, answer the given subquestions.

<!-- page 213 -->

[32] Source: 06_BUNDLE 21_paper_3.pdf | Q#14 (ID: 6406531045909)

Question 14 : 6406531045909
Total Mark : 0.00 | Type : COMPREHENSION

GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
Based on the above data, answer the given subquestions.

[33] Source: 06_BUNDLE 21_paper_4.pdf | Q#14 (ID: 6406531045479)

Question 14 : 6406531045479
Total Mark : 0.00 | Type : COMPREHENSION

GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
GAMES
The figure shows a game tree with evaluation function values at the leaf nodes.
The leaf nodes are labeled from A to H. Use these labels (A to H) in short answers.
Based on the above data, answer the given subquestions.

[34] Source: 07_BUNDLE 24_paper_1.pdf | Q#17 (ID: 640653904118)

Question 17 :
640653904118
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,H,I,J,K

[35] Source: 07_BUNDLE 24_paper_2.pdf | Q#14 (ID: 640653907215)

Question 14 : 640653907215
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to K. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.

GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to K. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[36] Source: 07_BUNDLE 24_paper_2.pdf | Q#17 (ID: 640653907218)

Question 17 :
640653907218
Total Mark : 1.00 | Type : SA

<!-- page 214 -->

List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F,G,H,K

[37] Source: 07_BUNDLE 24_paper_3.pdf | Q#14 (ID: 640653906776)

Question 14 : 640653906776
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to K. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several

nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to K. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[38] Source: 07_BUNDLE 24_paper_3.pdf | Q#17 (ID: 640653906779)

Question 17 :
640653906779
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F,G,H,K

[39] Source: 07_BUNDLE 24_paper_4.pdf | Q#17 (ID: 640653907776)

Question 17 :
640653907776
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,H,I,J,K

[40] Source: 08_BUNDLE 19_paper_1.pdf | Q#14 (ID: 640653815679)

Question 14 : 640653815679
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.

<!-- page 215 -->

GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[41] Source: 08_BUNDLE 19_paper_1.pdf | Q#17 (ID: 640653815682)

Question 17 :
640653815682
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G,I,J

[42] Source: 08_BUNDLE 19_paper_2.pdf | Q#14 (ID: 640653815286)

Question 14 : 640653815286
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.

GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[43] Source: 08_BUNDLE 19_paper_2.pdf | Q#17 (ID: 640653815289)

Question 17 :
640653815289
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G,I,J

[44] Source: 08_BUNDLE 19_paper_3.pdf | Q#14 (ID: 640653821144)

Question 14 : 640653821144
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.

<!-- page 216 -->

GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[45] Source: 08_BUNDLE 19_paper_3.pdf | Q#17 (ID: 640653821147)

Question 17 :
640653821147
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G,I,J

[46] Source: 08_BUNDLE 19_paper_4.pdf | Q#14 (ID: 640653820763)

Question 14 : 640653820763
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes.

GAMES The figure shows a game tree with evaluation function values at the leaf
nodes. The leaf nodes are labeled from A to J. Use these labels to enter a leaf
node or a list of leaf nodes in short answers (textbox). Tie-breaker: when several
nodes carry the same best cost then select the deepest node, if tie persists then
select the leftmost of the deepest nodes. Based on the above data, answer the
given subquestions.

[47] Source: 08_BUNDLE 19_paper_4.pdf | Q#17 (ID: 640653820766)

Question 17 :
640653820766
Total Mark : 1.00 | Type : SA
List the leaf nodes pruned by Alpha-Beta. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G,I,J

[48] Source: 09_BUNDLE 10_paper_1.pdf | Q#17 (ID: 640653701398)

Question 17 :
640653701398
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 217 -->

Accepted Answer : C,E,F

[49] Source: 09_BUNDLE 10_paper_2.pdf | Q#17 (ID: 640653696524)

Question 17 :
640653696524
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F

[50] Source: 09_BUNDLE 10_paper_3.pdf | Q#17 (ID: 640653696119)

Question 17 :
640653696119
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F

[51] Source: 09_BUNDLE 10_paper_4.pdf | Q#17 (ID: 640653698872)

Question 17 :
640653698872
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F

[52] Source: 09_BUNDLE 10_paper_5.pdf | Q#17 (ID: 640653698479)

Question 17 :
640653698479
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F

[53] Source: 09_BUNDLE 10_paper_6.pdf | Q#17 (ID: 640653699679)

Question 17 :
640653699679
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):

<!-- page 218 -->

Answer
Accepted Answer : C,E,F,I

[54] Source: 09_BUNDLE 10_paper_7.pdf | Q#17 (ID: 640653699266)

Question 17 : 640653699266
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of node labels in alphabetical order. NO
SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,E,F,I

[55] Source: 10_BUNDLE 11_paper_1.pdf | Q#16 (ID: 640653614403)

Question 16 :
640653614403
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[56] Source: 10_BUNDLE 11_paper_2.pdf | Q#16 (ID: 640653614033)

Question 16 : 640653614033
Total Mark : 1.00 | Type : SA
List the horizon nodes pruned by Alpha-Beta. Enter a comma separated list of node labels in alphabetical order. NO
SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[57] Source: 11_BUNDLE 22_paper_1.pdf | Q#16 (ID: 640653565043)

Question 16 :
640653565043
Total Mark : 1.00 | Type : SA

List all the horizon nodes pruned by Alpha-Beta. Enter a comma separated sorted
list of node labels. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,H,K,L

<!-- page 219 -->

8. Adversarial Search: SSS* Algorithm (75 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#10 (ID: 6406532280132)

Question 10 : 6406532280132
Total Mark : 1.00 | Type : SA
Let the SSS* algorithm process the subtree with h=30, identify the leaf node(s)
solved by the algorithm, and enter those nodes in the text box. (Note: when nodes
have the same h-value break ties in Depth-First search order.)

Enter a comma separated list of node labels. NO SPACES, TABS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,B

![image q0001 #2](../images/q0001/q0001_p219_02.png)


[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#10 (ID: 6406532265732)

Question 10 : 6406532265732
Total Mark : 1.00 | Type : SA
Let the SSS* algorithm process the subtree with h=20, identify the leaf node(s)
that never made it to the queue, and enter those nodes in the text box. (Note:
when nodes have the same h-value break ties in Depth-First search order.)
Enter a comma separated list of node labels. NO SPACES, TABS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : F,G,H

<!-- page 220 -->

![image q0002 #5](../images/q0002/q0002_p220_05.png)


[3] Source: 02_BUNDLE 44_paper_1.pdf | Q#14 (ID: 6406532126183)

Question 14 : 6406532126183
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: SSS STAR The figure shows a game tree with evaluation function values
at the horizon nodes. The horizon nodes are labeled from A to J. Where
applicable, use these labels in short answers. Tie-breaker: When several nodes
carry the same best cost then select the deepest node, if tie persists then select
the leftmost of the deepest nodes to break the tie.
Run SSS* algorithm on the game tree, then answer the sub-questions.

![image q0003 #3](../images/q0003/q0003_p220_03.png)


[4] Source: 02_BUNDLE 44_paper_1.pdf | Q#15 (ID: 6406532126184)

Question 15 :
6406532126184
Total Mark : 1.00 | Type : SA

Find the horizon nodes that are assigned SOLVED status by SSS* algorithm. Enter

<!-- page 221 -->

the labels of those nodes in the textbox, or enter NIL if no nodes are assigned
SOLVED status. Enter node labels as a comma separated list in alphabetical order.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,E,G,H,I,J

![image q0004 #4](../images/q0004/q0004_p221_04.png)


[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#16 (ID: 6406532126185)

Question 16 :
6406532126185
Total Mark : 1.00 | Type : SA
Find the SOLVED horizon nodes that are pruned from the queue by SSS*
algorithm, i.e., SOLVED horizon nodes removed from the queue when a MAX-
ancestor is SOLVED. Enter the labels of those nodes in the textbox, or enter NIL if
SOLVED nodes were never pruned. Enter node labels as a comma separated list in
alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,E,I,J

[6] Source: 02_BUNDLE 44_paper_2.pdf | Q#14 (ID: 6406532136637)

Question 14 : 6406532136637
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: SSS STAR The figure shows a game tree with evaluation function values
at the horizon nodes. The horizon nodes are labeled from A to J. Where
applicable, use these labels in short answers. Tie-breaker: When several nodes
carry the same best cost then select the deepest node, if tie persists then select
the leftmost of the deepest nodes to break the tie.
Run SSS* algorithm on the game tree, then answer the sub-questions.

<!-- page 222 -->

![image q0006 #1](../images/q0006/q0006_p222_01.png)


[7] Source: 02_BUNDLE 44_paper_2.pdf | Q#15 (ID: 6406532136638)

Question 15 :
6406532136638
Total Mark : 1.00 | Type : SA
Find the horizon nodes that are assigned SOLVED status by SSS* algorithm. Enter
the labels of those nodes in the textbox, or enter NIL if no nodes are assigned
SOLVED status. Enter node labels as a comma separated list in alphabetical order.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,E,F,G

[8] Source: 02_BUNDLE 44_paper_2.pdf | Q#16 (ID: 6406532136639)

Question 16 :
6406532136639
Total Mark : 1.00 | Type : SA
Find the SOLVED horizon nodes that are pruned from the queue by SSS*
algorithm, i.e., SOLVED horizon nodes removed from the queue when a MAX-
ancestor is SOLVED. Enter the labels of those nodes in the textbox, or enter NIL if
SOLVED nodes were never pruned. Enter node labels as a comma separated list in
alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,E,G

[9] Source: 03_BUNDLE 45_paper_1.pdf | Q#11 (ID: 6406531859408)

Question 11 : 6406531859408
Total Mark : 0.00 | Type : COMPREHENSION
GAMES: SSS STAR The figure shows a game tree with evaluation function values
at the horizon nodes. The horizon nodes are labeled from A to D. Use these labels
to enter a horizon node or a list of horizon nodes in short answers. Tie-breaker:
When several nodes carry the same best cost then select the deepest node, if tie
persists then select the leftmost of the deepest nodes to break the tie.

<!-- page 223 -->

Run SSS* algorithm on the game tree, then answer the sub-questions.

![image q0009 #2](../images/q0009/q0009_p223_02.png)


[10] Source: 05_BUNDLE 27_paper_1.pdf | Q#14 (ID: 6406531250059)

Question 14 : 6406531250059
Total Mark : 0.00 | Type : COMPREHENSION

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[11] Source: 05_BUNDLE 27_paper_1.pdf | Q#16 (ID: 6406531250061)

Question 16 :
6406531250061
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[12] Source: 05_BUNDLE 27_paper_1.pdf | Q#18 (ID: 6406531250063)

<!-- page 224 -->

Question 18 :
6406531250063
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

[13] Source: 05_BUNDLE 27_paper_2.pdf | Q#14 (ID: 6406531249585)

Question 14 : 6406531249585
Total Mark : 0.00 | Type : COMPREHENSION
GAMES

The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are labeled
from A to G. Use
these labels to enter a horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the deepest node, if tie persists then select the
leftmost of
the deepest nodes to break the tie.
GAMES
The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are labeled
from A to G. Use
these labels to enter a horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the deepest node, if tie persists then select the
leftmost of
the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[14] Source: 05_BUNDLE 27_paper_2.pdf | Q#16 (ID: 6406531249587)

Question 16 : 6406531249587
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

<!-- page 225 -->

![image q0014 #4](../images/q0014/q0014_p225_04.png)


[15] Source: 05_BUNDLE 27_paper_2.pdf | Q#18 (ID: 6406531249589)

Question 18 : 6406531249589
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

![image q0015 #4](../images/q0015/q0015_p225_04.png)


[16] Source: 05_BUNDLE 27_paper_3.pdf | Q#14 (ID: 6406531250735)

Question 14 : 6406531250735
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the horizon

<!-- page 226 -->

nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[17] Source: 05_BUNDLE 27_paper_3.pdf | Q#16 (ID: 6406531250737)

Question 16 :
6406531250737
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G

[18] Source: 05_BUNDLE 27_paper_3.pdf | Q#18 (ID: 6406531250739)

Question 18 :
6406531250739
Total Mark : 1.00 | Type : SA

List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D,E

[19] Source: 05_BUNDLE 27_paper_4.pdf | Q#14 (ID: 6406531250340)

Question 14 : 6406531250340
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the

<!-- page 227 -->

deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[20] Source: 05_BUNDLE 27_paper_4.pdf | Q#16 (ID: 6406531250342)

Question 16 :
6406531250342
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G

[21] Source: 05_BUNDLE 27_paper_4.pdf | Q#18 (ID: 6406531250344)

Question 18 :
6406531250344
Total Mark : 1.00 | Type : SA

List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D,E

[22] Source: 05_BUNDLE 27_paper_5.pdf | Q#14 (ID: 6406531245871)

Question 14 : 6406531245871
Total Mark : 0.00 | Type : COMPREHENSION

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[23] Source: 05_BUNDLE 27_paper_5.pdf | Q#16 (ID: 6406531245873)

Question 16 :
6406531245873
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.

<!-- page 228 -->

Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[24] Source: 05_BUNDLE 27_paper_5.pdf | Q#18 (ID: 6406531245875)

Question 18 :
6406531245875
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

[25] Source: 05_BUNDLE 27_paper_6.pdf | Q#14 (ID: 6406531245465)

Question 14 : 6406531245465
Total Mark : 0.00 | Type : COMPREHENSION

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[26] Source: 05_BUNDLE 27_paper_6.pdf | Q#16 (ID: 6406531245467)

Question 16 :
6406531245467
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[27] Source: 05_BUNDLE 27_paper_6.pdf | Q#18 (ID: 6406531245469)

Question 18 :
6406531245469
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*.

<!-- page 229 -->

Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

[28] Source: 05_BUNDLE 27_paper_7.pdf | Q#14 (ID: 6406531251603)

Question 14 : 6406531251603
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[29] Source: 05_BUNDLE 27_paper_7.pdf | Q#16 (ID: 6406531251605)

Question 16 :
6406531251605
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):

Answer
Accepted Answer : C,F,G

[30] Source: 05_BUNDLE 27_paper_7.pdf | Q#18 (ID: 6406531251607)

Question 18 :
6406531251607
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D,E

[31] Source: 05_BUNDLE 27_paper_8.pdf | Q#14 (ID: 6406531251146)

Question 14 : 6406531251146
Total Mark : 0.00 | Type : COMPREHENSION
GAMES

<!-- page 230 -->

The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.

GAMES
The figure shows a game tree with evaluation function values at the horizon
nodes. The horizon nodes are labeled from A to G. Use these labels to enter a
horizon node or a list of horizon nodes in short answers (textbox).
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes to
break the tie.
Based on the above data, answer the given subquestions.

[32] Source: 05_BUNDLE 27_paper_8.pdf | Q#16 (ID: 6406531251148)

Question 16 :
6406531251148
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : C,F,G

[33] Source: 05_BUNDLE 27_paper_8.pdf | Q#18 (ID: 6406531251150)

Question 18 :
6406531251150
Total Mark : 1.00 | Type : SA

List the horizon nodes SOLVED by SSS*.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D,E

[34] Source: 06_BUNDLE 21_paper_1.pdf | Q#18 (ID: 6406531041213)

Question 18 :
6406531041213
Total Mark : 1.00 | Type : SA
List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):

<!-- page 231 -->

Answer
Accepted Answer : A,B,C,F

[35] Source: 06_BUNDLE 21_paper_2.pdf | Q#18 (ID: 6406531040789)

Question 18 :
6406531040789
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,C,F

[36] Source: 06_BUNDLE 21_paper_3.pdf | Q#18 (ID: 6406531045913)

Question 18 :
6406531045913
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
Enter a comma separated list of leaf-node labels in alphabetical order. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,C,F

[37] Source: 06_BUNDLE 21_paper_4.pdf | Q#18 (ID: 6406531045483)

Question 18 :
6406531045483
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.
List the leaf nodes solved (assigned SOLVED status) by SSS*, and enter the labels
(A to H) of those leaf nodes in alphabetical order.
Tie-breaker: when several nodes carry the same best cost then select the
deepest node, if tie persists then select the leftmost of the deepest nodes.

<!-- page 232 -->

Enter a comma separated list of leaf-node labels in alphabetical order. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,C,F

[38] Source: 07_BUNDLE 24_paper_1.pdf | Q#18 (ID: 640653904119)

Question 18 :
640653904119
Total Mark : 1.00 | Type : SA
List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,G

[39] Source: 07_BUNDLE 24_paper_2.pdf | Q#18 (ID: 640653907219)

Question 18 :
640653907219
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,I,J

[40] Source: 07_BUNDLE 24_paper_3.pdf | Q#18 (ID: 640653906780)

Question 18 :
640653906780
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,I,J

[41] Source: 07_BUNDLE 24_paper_4.pdf | Q#18 (ID: 640653907777)

Question 18 :
640653907777
Total Mark : 1.00 | Type : SA
List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,G

[42] Source: 08_BUNDLE 19_paper_1.pdf | Q#18 (ID: 640653815683)

<!-- page 233 -->

Question 18 :
640653815683
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,H

[43] Source: 08_BUNDLE 19_paper_2.pdf | Q#18 (ID: 640653815290)

Question 18 :
640653815290
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,H

[44] Source: 08_BUNDLE 19_paper_3.pdf | Q#18 (ID: 640653821148)

Question 18 :
640653821148
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,H

[45] Source: 08_BUNDLE 19_paper_4.pdf | Q#18 (ID: 640653820767)

Question 18 :
640653820767
Total Mark : 1.00 | Type : SA

List the leaf nodes solved (assigned SOLVED status) by SSS*. Enter a comma
separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,D,E,H

[46] Source: 09_BUNDLE 10_paper_1.pdf | Q#14 (ID: 640653701395)

Question 14 : 640653701395
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-

breaker: when several nodes carry the same best cost then select the deepest

<!-- page 234 -->

node, if tie persists then select the leftmost of the deepest nodes to break the tie.
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[47] Source: 09_BUNDLE 10_paper_1.pdf | Q#16 (ID: 640653701397)

Question 16 :
640653701397
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,I

[48] Source: 09_BUNDLE 10_paper_1.pdf | Q#18 (ID: 640653701399)

Question 18 :
640653701399
Total Mark : 1.00 | Type : SA
List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F

[49] Source: 09_BUNDLE 10_paper_2.pdf | Q#14 (ID: 640653696521)

Question 14 : 640653696521
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.

GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[50] Source: 09_BUNDLE 10_paper_2.pdf | Q#16 (ID: 640653696523)

Question 16 :
640653696523
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.

<!-- page 235 -->

Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,I

[51] Source: 09_BUNDLE 10_paper_2.pdf | Q#18 (ID: 640653696525)

Question 18 :
640653696525
Total Mark : 1.00 | Type : SA

List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F

[52] Source: 09_BUNDLE 10_paper_3.pdf | Q#14 (ID: 640653696116)

Question 14 : 640653696116
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.

GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[53] Source: 09_BUNDLE 10_paper_3.pdf | Q#16 (ID: 640653696118)

Question 16 :
640653696118
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,I

[54] Source: 09_BUNDLE 10_paper_3.pdf | Q#18 (ID: 640653696120)

Question 18 :
640653696120
Total Mark : 1.00 | Type : SA

List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):

<!-- page 236 -->

Answer
Accepted Answer : B,C,E,F

[55] Source: 09_BUNDLE 10_paper_4.pdf | Q#14 (ID: 640653698869)

Question 14 : 640653698869
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.

GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[56] Source: 09_BUNDLE 10_paper_4.pdf | Q#16 (ID: 640653698871)

Question 16 :
640653698871
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,I

[57] Source: 09_BUNDLE 10_paper_4.pdf | Q#18 (ID: 640653698873)

Question 18 :
640653698873
Total Mark : 1.00 | Type : SA

List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F

[58] Source: 09_BUNDLE 10_paper_5.pdf | Q#14 (ID: 640653698476)

Question 14 : 640653698476
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.

GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to

<!-- page 237 -->

enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[59] Source: 09_BUNDLE 10_paper_5.pdf | Q#16 (ID: 640653698478)

Question 16 :
640653698478
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,I

[60] Source: 09_BUNDLE 10_paper_5.pdf | Q#18 (ID: 640653698480)

Question 18 :
640653698480
Total Mark : 1.00 | Type : SA

List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F

[61] Source: 09_BUNDLE 10_paper_6.pdf | Q#14 (ID: 640653699676)

Question 14 : 640653699676
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.

GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to I. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

[62] Source: 09_BUNDLE 10_paper_6.pdf | Q#16 (ID: 640653699678)

Question 16 :
640653699678
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):

<!-- page 238 -->

Answer
Accepted Answer : G,H

[63] Source: 09_BUNDLE 10_paper_6.pdf | Q#18 (ID: 640653699680)

Question 18 :
640653699680
Total Mark : 1.00 | Type : SA

List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a
comma separated list of node labels in alphabetical order. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F,I

[64] Source: 09_BUNDLE 10_paper_7.pdf | Q#14 (ID: 640653699263)

Question 14 : 640653699263
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are
labeled from A
to I. Use these labels to enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-breaker: when
several nodes
carry the same best cost then select the deepest node, if tie persists then select the leftmost of the deepest nodes to
break the
tie.
GAMES The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are
labeled from A
to I. Use these labels to enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-breaker: when
several nodes
carry the same best cost then select the deepest node, if tie persists then select the leftmost of the deepest nodes to
break the
tie. Based on the above data, answer the given subquestions.

![image q0064 #2](../images/q0064/q0064_p238_02.png)


[65] Source: 09_BUNDLE 10_paper_7.pdf | Q#16 (ID: 640653699265)

<!-- page 239 -->

Question 16 : 640653699265
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in alphabetical order. Enter a comma
separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : G,H

[66] Source: 09_BUNDLE 10_paper_7.pdf | Q#18 (ID: 640653699267)

Question 18 : 640653699267
Total Mark : 1.00 | Type : SA
List the horizon nodes not processed (neither LIVE nor SOLVED) by SSS*. Enter a comma separated list of node
labels in
alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format:
X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,C,E,F,I

[67] Source: 10_BUNDLE 11_paper_1.pdf | Q#13 (ID: 640653614400)

Question 13 : 640653614400
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to G. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
GAMES The figure shows a game tree with evaluation function values at the
horizon nodes. The horizon nodes are labeled from A to G. Use these labels to
enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-
breaker: when several nodes carry the same best cost then select the deepest
node, if tie persists then select the leftmost of the deepest nodes to break the tie.
Based on the above data, answer the given subquestions.

![image q0067 #1](../images/q0067/q0067_p239_01.png)


[68] Source: 10_BUNDLE 11_paper_1.pdf | Q#15 (ID: 640653614402)

<!-- page 240 -->

Question 15 :
640653614402
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[69] Source: 10_BUNDLE 11_paper_1.pdf | Q#17 (ID: 640653614404)

Question 17 :
640653614404
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*. Enter a comma separated list of node
labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

[70] Source: 10_BUNDLE 11_paper_2.pdf | Q#13 (ID: 640653614030)

Question 13 : 640653614030
Total Mark : 0.00 | Type : COMPREHENSION
GAMES The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are
labeled from A
to G. Use these labels to enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-breaker: when
several
nodes carry the same best cost then select the deepest node, if tie persists then select the leftmost of the deepest
nodes to
break the tie.
GAMES The figure shows a game tree with evaluation function values at the horizon nodes. The horizon nodes are
labeled from A
to G. Use these labels to enter a horizon node or a list of horizon nodes in short answers (textbox). Tie-breaker: when
several
nodes carry the same best cost then select the deepest node, if tie persists then select the leftmost of the deepest
nodes to
break the tie. Based on the above data, answer the given subquestions.

<!-- page 241 -->

![image q0070 #2](../images/q0070/q0070_p241_02.png)


[71] Source: 10_BUNDLE 11_paper_2.pdf | Q#15 (ID: 640653614032)

Question 15 : 640653614032
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the node labels in alphabetical order. Enter a comma
separated list of
node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : F,G

[72] Source: 10_BUNDLE 11_paper_2.pdf | Q#17 (ID: 640653614034)

Question 17 : 640653614034
Total Mark : 1.00 | Type : SA
List the horizon nodes SOLVED by SSS*. Enter a comma separated list of node labels in alphabetical order. NO
SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,F,G

[73] Source: 11_BUNDLE 22_paper_1.pdf | Q#13 (ID: 640653565040)

Question 13 : 640653565040
Total Mark : 0.00 | Type : COMPREHENSION
GAMES
The figure shows a 3-ply game tree with evaluation function values defined at
horizon. The nodes in the horizon are labeled from A to L. Use these labels when
asked to enter a horizon node or a list of horizon nodes. Tie-breaker: when several
nodes qualify then select the left most node, if tie persists then select the
deepest node among the left most nodes.
GAMES
The figure shows a 3-ply game tree with evaluation function values defined at
horizon. The nodes in the horizon are labeled from A to L. Use these labels when
asked to enter a horizon node or a list of horizon nodes. Tie-breaker: when several
nodes qualify then select the left most node, if tie persists then select the
deepest node among the left most nodes. Based on the above data, answer the

<!-- page 242 -->

given subquestions.

![image q0073 #2](../images/q0073/q0073_p242_02.png)


[74] Source: 11_BUNDLE 22_paper_1.pdf | Q#15 (ID: 640653565042)

Question 15 :
640653565042
Total Mark : 1.00 | Type : SA
List the horizon nodes in the best strategy for MAX. Enter the nodes in the
ascending order of node labels. Enter a comma separated list of node labels. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,D

[75] Source: 11_BUNDLE 22_paper_1.pdf | Q#17 (ID: 640653565044)

Question 17 :
640653565044
Total Mark : 1.00 | Type : SA
Force the MinMax value to 98 by changing the eval of only one horizon node.
Select the horizon node that you want to change and select the smallest possible
value for that node. Enter the node label and the new value as a comma
separated list. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: X,17
Answer (Alphanumeric):
Answer
Accepted Answer : E,98

<!-- page 243 -->

9. CSP Modeling & Consistency (35 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#27 (ID: 6406532280149)

Question 27 : 6406532280149
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION Consider a CSP over 3 variables A, B, C, where the
domains and constraints are:

where, mod(n,d) returns the remainder after dividing integer n by integer d, for
example, mod(8,3)=2, mod(12,3)=0, mod(16,3)=1. Compute the three constraints
such that the values are from respective domains, draw the constraint graph and
matching-diagram, then answer the given sub-questions.

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#28 (ID: 6406532280150)

Question 28 :
6406532280150
Total Mark : 1.00 | Type : MCQ
Is the given CSP network 3-consistent?
OPTIONS :
Yes
No
Cannot be determined because 3-consistency requires a 4th variable.

![image q0002 #6](../images/q0002/q0002_p243_06.png)


[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#29 (ID: 6406532280151)

Question 29 :
6406532280151
Total Mark : 1.00 | Type : SA
Count the number of solutions to the given CSP. Enter the count in the text box.
Enter an integer.
Answer (Numeric):

Answer
Accepted Answer : 2

<!-- page 244 -->

![image q0003 #4](../images/q0003/q0003_p244_04.png)


[4] Source: 01_BUNDLE 54_paper_1.pdf | Q#30 (ID: 6406532280152)

Question 30 :
6406532280152
Total Mark : 1.00 | Type : SA
If the 8-Queens problem is modelled as a Binary Constraint Network, the number
of binary relations in the constraint set will be __________ . Enter an integer.
Answer (Numeric):
Answer
Accepted Answer : 28

[5] Source: 01_BUNDLE 54_paper_1.pdf | Q#31 (ID: 6406532280153)

Question 31 :
6406532280153
Total Mark : 1.00 | Type : SA
When is a CSP network considered to be i-Consistent? Give a precise and concise
answer. NOTE: Your answer should not exceed 64 words. Max Word Count : 64
Min Word Count : 0 Highlight min word : Yes Single Line Response : No Number of
Rows : 10 Number Of Columns : 70
Answer (Alphanumeric):
Answer
Accepted Answer :

[6] Source: 01_BUNDLE 54_paper_2.pdf | Q#27 (ID: 6406532265749)

Question 27 : 6406532265749
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION Consider a CSP over 3 variables A, B, C, where the
domains and constraints are:

where, mod(n,d) returns the remainder after dividing integer n by integer d, for
example, mod(8,3)=2, mod(12,3)=0, mod(16,3)=1. Compute the three constraints
such that the values are from respective domains, draw the constraint graph and
matching-diagram, then answer the sub-questions.

[7] Source: 01_BUNDLE 54_paper_2.pdf | Q#28 (ID: 6406532265750)

Question 28 :
6406532265750
Total Mark : 1.00 | Type : MCQ
Is the given CSP network 3-consistent?
OPTIONS :
Yes
No

<!-- page 245 -->

Cannot be determined because 3-consistency requires a 4th variable.

![image q0007 #1](../images/q0007/q0007_p245_01.png)


[8] Source: 01_BUNDLE 54_paper_2.pdf | Q#29 (ID: 6406532265751)

Question 29 :
6406532265751
Total Mark : 1.00 | Type : SA
Count the number of solutions to the given CSP. Enter the count in the text box.
Enter an integer.
Answer (Numeric):
Answer

Accepted Answer : 2

![image q0008 #4](../images/q0008/q0008_p245_04.png)


[9] Source: 01_BUNDLE 54_paper_2.pdf | Q#30 (ID: 6406532265752)

Question 30 :
6406532265752
Total Mark : 1.00 | Type : MSQ
In the given CSP, constraints are defined between every pair of variables. But in
general, for Binary CSPs of n variables, if the number of binary constraints is less
than nC2 then __________ .
OPTIONS :
that network can be solved
that network cannot be solved
that network may or may not have a solution
that network will always have a solution
that network will never have a solution

[10] Source: 01_BUNDLE 54_paper_2.pdf | Q#31 (ID: 6406532265753)

<!-- page 246 -->

Question 31 :
6406532265753
Total Mark : 1.00 | Type : SA
When is a CSP network considered to be i-Consistent? Give a precise and concise
answer. NOTE: Your answer should not exceed 64 words. Max Word Count : 64
Min Word Count : 0 Highlight min word : Yes Single Line Response : No Number of
Rows : 10 Number Of Columns : 70
Answer (Alphanumeric):
Answer
Accepted Answer :

[11] Source: 02_BUNDLE 44_paper_1.pdf | Q#37 (ID: 6406532126206)

Question 37 : 6406532126206
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION Consider a CSP over 3 variables A, B, C where the
domains and constraints are:
where, mod(n,d) returns the remainder after dividing n by d, for example,
mod(8,3)=2, mod(6,7)=6, mod(8,7)=1. Compute the three relations to match the
domain constraints,then draw the constraint graph and matching-diagram,and
then answer the sub-questions.

![image q0011 #2](../images/q0011/q0011_p246_02.png)


[12] Source: 02_BUNDLE 44_paper_1.pdf | Q#40 (ID: 6406532126209)

Question 40 :
6406532126209
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc-consistent?
OPTIONS :
Yes
No
Cannot be determined

[13] Source: 02_BUNDLE 44_paper_1.pdf | Q#42 (ID: 6406532126211)

Question 42 :
6406532126211
Total Mark : 1.00 | Type : SA
Does the given CSP have a solution? Enter the solution for the variables A,B,C as
a comma separated list. Enter NIL if there is no solution. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 1,2,3 Answers Case
Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2,4,1

[14] Source: 02_BUNDLE 44_paper_2.pdf | Q#37 (ID: 6406532136660)

<!-- page 247 -->

Question 37 : 6406532136660
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION Consider a CSP over 3 variables A, B, C where the
domains and constraints are:
where, mod(n,d) returns the remainder after dividing n by d, for example,
mod(8,3)=2, mod(12,4)=0, mod(9,4)=1. Compute the three relations to match the
domain constraints, then draw the constraint graph and matching-diagram, and
then answer the sub-questions.

![image q0014 #5](../images/q0014/q0014_p247_05.png)


[15] Source: 02_BUNDLE 44_paper_2.pdf | Q#40 (ID: 6406532136663)

Question 40 :
6406532136663
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc-consistent?
OPTIONS :
Yes
No
Cannot be determined

[16] Source: 02_BUNDLE 44_paper_2.pdf | Q#42 (ID: 6406532136665)

Question 42 :
6406532136665
Total Mark : 1.00 | Type : SA
Does the given CSP have a solution? Enter the solution for the variables A,B,C as
a comma separated list. Enter NIL if there is no solution. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 1,2,3 Answers Case
Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2,2,1

[17] Source: 03_BUNDLE 45_paper_1.pdf | Q#31 (ID: 6406531859428)

Question 31 : 6406531859428
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION Consider a CSP over 3 variables A, B, C (processed
in that order) with domains and constraints as shown below.
Draw the constraint graph and matching-diagram then answer the sub-questions.

<!-- page 248 -->

![image q0017 #3](../images/q0017/q0017_p248_03.png)


[18] Source: 03_BUNDLE 45_paper_1.pdf | Q#32 (ID: 6406531859429)

Question 32 :
6406531859429
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc consistent?
OPTIONS :
Yes
No
Cannot be determined

![image q0018 #4](../images/q0018/q0018_p248_04.png)


[19] Source: 03_BUNDLE 45_paper_1.pdf | Q#34 (ID: 6406531859431)

Question 34 :
6406531859431
Total Mark : 1.00 | Type : SA
Does the given CSP have a solution? Enter the solution for the variables A,B,C as
a comma separated list. Enter NIL if there is no solution. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: 1,2,3 Answers Case
Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2,6,8

[20] Source: 04_BUNDLE 32_paper_1.pdf | Q#33 (ID: 6406531433689)

Question 33 : 6406531433689
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
CONSTRAINT SATISFACTION

<!-- page 249 -->

![image q0020 #3](../images/q0020/q0020_p249_03.png)


[21] Source: 04_BUNDLE 32_paper_1.pdf | Q#34 (ID: 6406531433690)

Question 34 :
6406531433690
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc consistent?
OPTIONS :
Yes
No
Cannot be determined

[22] Source: 04_BUNDLE 32_paper_1.pdf | Q#35 (ID: 6406531433691)

Question 35 :
6406531433691
Total Mark : 1.00 | Type : MCQ
Is the given CSP path consistent?
OPTIONS :
No
Yes
Cannot be determined

[23] Source: 04_BUNDLE 32_paper_1.pdf | Q#36 (ID: 6406531433692)

Question 36 :
6406531433692
Total Mark : 1.00 | Type : SA

Does the given CSP have a solution? Enter the solution for regions A,B,C as a
comma separated list of colours. Enter NIL if there is no solution.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: r,b,r
Answer (Alphanumeric):
Answer
Accepted Answer : g,r,b

[24] Source: 04_BUNDLE 32_paper_2.pdf | Q#33 (ID: 6406531433262)

Question 33 : 6406531433262
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
CONSTRAINT SATISFACTION

<!-- page 250 -->

![image q0024 #2](../images/q0024/q0024_p250_02.png)


[25] Source: 04_BUNDLE 32_paper_2.pdf | Q#34 (ID: 6406531433263)

Question 34 :
6406531433263
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc consistent?
OPTIONS :
Yes
No
Cannot be determined

[26] Source: 04_BUNDLE 32_paper_2.pdf | Q#35 (ID: 6406531433264)

Question 35 :
6406531433264
Total Mark : 1.00 | Type : MCQ
Is the given CSP path consistent?
OPTIONS :
No
Yes
Cannot be determined

[27] Source: 04_BUNDLE 32_paper_2.pdf | Q#36 (ID: 6406531433265)

Question 36 :
6406531433265
Total Mark : 1.00 | Type : SA

Does the given CSP have a solution? Enter the solution for regions A,B,C as a
comma separated list of colours. Enter NIL if there is no solution.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: r,b,r
Answer (Alphanumeric):
Answer
Accepted Answer : g,r,b

[28] Source: 04_BUNDLE 32_paper_3.pdf | Q#33 (ID: 6406531424256)

Question 33 : 6406531424256
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION

<!-- page 251 -->

CONSTRAINT SATISFACTION

![image q0028 #3](../images/q0028/q0028_p251_03.png)


[29] Source: 04_BUNDLE 32_paper_3.pdf | Q#34 (ID: 6406531424257)

Question 34 : 6406531424257
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc consistent?
OPTIONS :
Yes
No
Cannot be determined

[30] Source: 04_BUNDLE 32_paper_3.pdf | Q#35 (ID: 6406531424258)

Question 35 : 6406531424258
Total Mark : 1.00 | Type : MCQ
Is the given CSP path consistent?
OPTIONS :
No
Yes
Cannot be determined

[31] Source: 04_BUNDLE 32_paper_3.pdf | Q#36 (ID: 6406531424259)

Question 36 : 6406531424259
Total Mark : 1.00 | Type : SA
Does the given CSP have a solution? Enter the solution for regions A,B,C as a comma separated list of colours. Enter
NIL if there is
no solution.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: r,b,r
Answer (Alphanumeric):
Answer
Accepted Answer : g,r,b

[32] Source: 04_BUNDLE 32_paper_4.pdf | Q#33 (ID: 6406531423393)

Question 33 : 6406531423393
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
CONSTRAINT SATISFACTION

<!-- page 252 -->

![image q0032 #3](../images/q0032/q0032_p252_03.png)


[33] Source: 04_BUNDLE 32_paper_4.pdf | Q#34 (ID: 6406531423394)

Question 34 :
6406531423394
Total Mark : 1.00 | Type : MCQ
Is the given CSP arc consistent?
OPTIONS :
Yes
No
Cannot be determined

[34] Source: 04_BUNDLE 32_paper_4.pdf | Q#35 (ID: 6406531423395)

Question 35 :
6406531423395
Total Mark : 1.00 | Type : MCQ
Is the given CSP path consistent?
OPTIONS :
No
Yes
Cannot be determined

[35] Source: 04_BUNDLE 32_paper_4.pdf | Q#36 (ID: 6406531423396)

Question 36 :
6406531423396
Total Mark : 1.00 | Type : SA

Does the given CSP have a solution? Enter the solution for regions A,B,C as a
comma separated list of colours. Enter NIL if there is no solution.
NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: r,b,r
Answer (Alphanumeric):
Answer
Accepted Answer : g,r,b

<!-- page 253 -->

10. Waltz Algorithm & 2D Line-Drawing Labeling (85 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#20 (ID: 6406532280142)

Question 20 :
6406532280142
Total Mark : 1.00 | Type : SA
Determine the proposition(s) in the current state that will trigger the popping of
ACTION-3, ACTION-2 and ACTION-1 in that order. Enter those propositions (in
sorted order) in the text box. Enter NIL or enter a comma separated list of
propositions in alphabetical order. NO SPACES, TABS OR EXTRANEOUS
CHARACTERS. Answer format: armEmpty,clear(X),holding(X),on(X,Y),onTable(X)
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : holding(A)

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#32 (ID: 6406532280154)

Question 32 :
6406532280154
Total Mark : 1.00 | Type : MSQ
The Waltz Algorithm __________ .
OPTIONS :
can process 2D drawings showing cracks and shadows
can process vertices with more than 3 edges
cannot process objects with cracks and shadows
can only process trihedral objects without cracks and shadows
can remove cracks and shadows from the 2D line drawing
runs in time proportional to log(Edge Count) + log(Vertex Count)

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#20 (ID: 6406532265742)

Question 20 :
6406532265742
Total Mark : 1.00 | Type : SA
Determine the proposition(s) in the current state that will trigger the popping of
ACTION-3 and ACTION-2 in that order. Enter those propositions (in sorted order) in
the text box. Enter NIL or enter a comma separated list of propositions in
alphabetical order. NO SPACES, TABS OR EXTRANEOUS CHARACTERS. Answer
format: armEmpty,clear(X),holding(X),on(X,Y),onTable(X) Answers Case Sensitive :
No
Answer (Alphanumeric):
Answer
Accepted Answer : holding(A)

[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#32 (ID: 6406532265754)

Question 32 :
6406532265754
Total Mark : 1.00 | Type : MSQ
The Waltz Algorithm __________
OPTIONS :
can process 2D drawings showing cracks and shadows
can process vertices with more than 3 edges
cannot process objects with cracks and shadows
can only process trihedral objects without cracks or shadows
can detect and remove cracks and shadows from the 2D line drawing

<!-- page 254 -->

runs in time proportional to log(Edge Count) + log(Vertex Count)

[5] Source: 05_BUNDLE 27_paper_1.pdf | Q#32 (ID: 6406531250077)

Question 32 : 6406531250077
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.

CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems in the given subquestions.

[6] Source: 05_BUNDLE 27_paper_1.pdf | Q#33 (ID: 6406531250078)

Question 33 :
6406531250078
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

<!-- page 255 -->

![image q0006 #2](../images/q0006/q0006_p255_02.png)


[7] Source: 05_BUNDLE 27_paper_1.pdf | Q#34 (ID: 6406531250079)

Question 34 :
6406531250079
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 256 -->

![image q0007 #2](../images/q0007/q0007_p256_02.png)


[8] Source: 05_BUNDLE 27_paper_2.pdf | Q#32 (ID: 6406531249603)

Question 32 : 6406531249603
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of trihedral objects is provided
below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These junctions provide constraints on the
possible
edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,
use the labels in short
answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of trihedral objects is provided
below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These junctions provide constraints on the
possible
edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,
use the labels in short
answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all the edges and junctions can be
assigned labels
that are consistent with each other, otherwise the drawing is considered to be inconsistent and all labels are reset to
NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the 2D line drawings in the sub-questions.
Choose a
suitable edge and junction order for solving the problems in the given subquestions.

<!-- page 257 -->

![image q0008 #5](../images/q0008/q0008_p257_05.png)


[9] Source: 05_BUNDLE 27_paper_2.pdf | Q#33 (ID: 6406531249604)

Question 33 : 6406531249604
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

![image q0009 #3](../images/q0009/q0009_p257_03.png)


<!-- page 258 -->

[10] Source: 05_BUNDLE 27_paper_2.pdf | Q#34 (ID: 6406531249605)

Question 34 : 6406531249605
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0010 #1](../images/q0010/q0010_p258_01.png)


![image q0010 #2](../images/q0010/q0010_p258_02.png)


[11] Source: 05_BUNDLE 27_paper_3.pdf | Q#32 (ID: 6406531250753)

<!-- page 259 -->

Question 32 : 6406531250753
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.

CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.
Based on the above data, answer the given subquestions.

[12] Source: 05_BUNDLE 27_paper_3.pdf | Q#33 (ID: 6406531250754)

Question 33 :
6406531250754
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,L5,T4

<!-- page 260 -->

![image q0012 #1](../images/q0012/q0012_p260_01.png)


[13] Source: 05_BUNDLE 27_paper_3.pdf | Q#34 (ID: 6406531250755)

Question 34 :
6406531250755
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that

order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0013 #3](../images/q0013/q0013_p260_03.png)


<!-- page 261 -->

![image q0013 #4](../images/q0013/q0013_p261_04.png)


[14] Source: 05_BUNDLE 27_paper_4.pdf | Q#32 (ID: 6406531250358)

Question 32 : 6406531250358
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.

CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.
Based on the above data, answer the given subquestions.

[15] Source: 05_BUNDLE 27_paper_4.pdf | Q#33 (ID: 6406531250359)

Question 33 :
6406531250359
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

<!-- page 262 -->

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,L5,T4

![image q0015 #5](../images/q0015/q0015_p262_05.png)


[16] Source: 05_BUNDLE 27_paper_4.pdf | Q#34 (ID: 6406531250360)

Question 34 :
6406531250360
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that

order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer

<!-- page 263 -->

format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0016 #3](../images/q0016/q0016_p263_03.png)


![image q0016 #4](../images/q0016/q0016_p263_04.png)


[17] Source: 05_BUNDLE 27_paper_5.pdf | Q#32 (ID: 6406531245889)

Question 32 : 6406531245889
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.

CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in

<!-- page 264 -->

2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems in the given subquestions.

[18] Source: 05_BUNDLE 27_paper_5.pdf | Q#33 (ID: 6406531245890)

Question 33 :
6406531245890
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

![image q0018 #5](../images/q0018/q0018_p264_05.png)


<!-- page 265 -->

[19] Source: 05_BUNDLE 27_paper_5.pdf | Q#34 (ID: 6406531245891)

Question 34 :
6406531245891
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0019 #6](../images/q0019/q0019_p265_06.png)


[20] Source: 05_BUNDLE 27_paper_6.pdf | Q#32 (ID: 6406531245483)

Question 32 : 6406531245483
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION

<!-- page 266 -->

The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems in the given subquestions.

[21] Source: 05_BUNDLE 27_paper_6.pdf | Q#33 (ID: 6406531245484)

Question 33 :
6406531245484
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

[22] Source: 05_BUNDLE 27_paper_6.pdf | Q#34 (ID: 6406531245485)

Question 34 :
6406531245485
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.

<!-- page 267 -->

Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[23] Source: 05_BUNDLE 27_paper_7.pdf | Q#32 (ID: 6406531251621)

Question 32 : 6406531251621
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.
Based on the above data, answer the given subquestions.

[24] Source: 05_BUNDLE 27_paper_7.pdf | Q#33 (ID: 6406531251622)

Question 33 :
6406531251622
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):

<!-- page 268 -->

Answer
Accepted Answer : Y1,W1,L5,T4

[25] Source: 05_BUNDLE 27_paper_7.pdf | Q#34 (ID: 6406531251623)

Question 34 :
6406531251623
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):

Answer
Accepted Answer : NIL

[26] Source: 05_BUNDLE 27_paper_8.pdf | Q#32 (ID: 6406531251164)

Question 32 : 6406531251164
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.
Based on the above data, answer the given subquestions.

<!-- page 269 -->

[27] Source: 05_BUNDLE 27_paper_8.pdf | Q#33 (ID: 6406531251165)

Question 33 :
6406531251165
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,L5,T4

[28] Source: 05_BUNDLE 27_paper_8.pdf | Q#34 (ID: 6406531251166)

Question 34 :
6406531251166
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
X9,Y9,Z9,W9
Answer (Alphanumeric):

Answer
Accepted Answer : NIL

[29] Source: 06_BUNDLE 21_paper_1.pdf | Q#32 (ID: 6406531041227)

Question 32 : 6406531041227
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing

of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in

<!-- page 270 -->

2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.

[30] Source: 06_BUNDLE 21_paper_1.pdf | Q#33 (ID: 6406531041228)

Question 33 :
6406531041228
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,Y9

Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[31] Source: 06_BUNDLE 21_paper_1.pdf | Q#34 (ID: 6406531041229)

Question 34 :
6406531041229
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,

<!-- page 271 -->

BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,Y9
Answer (Alphanumeric):
Answer
Accepted Answer : L3,W3,L5,L6

[32] Source: 06_BUNDLE 21_paper_2.pdf | Q#32 (ID: 6406531040803)

Question 32 : 6406531040803
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.

[33] Source: 06_BUNDLE 21_paper_2.pdf | Q#33 (ID: 6406531040804)

Question 33 :
6406531040804
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer

<!-- page 272 -->

format:
Y9,T9,W9,Y9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[34] Source: 06_BUNDLE 21_paper_2.pdf | Q#34 (ID: 6406531040805)

Question 34 :
6406531040805
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,Y9
Answer (Alphanumeric):
Answer
Accepted Answer : L3,W3,L5,L6

[35] Source: 06_BUNDLE 21_paper_3.pdf | Q#32 (ID: 6406531045927)

Question 32 : 6406531045927
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in

2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order

<!-- page 273 -->

for solving the problems.

[36] Source: 06_BUNDLE 21_paper_3.pdf | Q#33 (ID: 6406531045928)

Question 33 :
6406531045928
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : L2,Y1,L3,W3

![image q0036 #1](../images/q0036/q0036_p273_01.png)


[37] Source: 06_BUNDLE 21_paper_3.pdf | Q#34 (ID: 6406531045929)

Question 34 :
6406531045929
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing

<!-- page 274 -->

shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0037 #2](../images/q0037/q0037_p274_02.png)


[38] Source: 06_BUNDLE 21_paper_4.pdf | Q#32 (ID: 6406531045497)

Question 32 : 6406531045497
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in

2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3,
Y1, Y2, Y3. When required, use the labels in short answers.

<!-- page 275 -->

Note: A 2D line drawing of trihedral objects is considered to be consistent if all
the edges and junctions can be assigned labels that are consistent with each
other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the
2D line drawings in the sub-questions. Choose a suitable edge and junction order
for solving the problems.

[39] Source: 06_BUNDLE 21_paper_4.pdf | Q#33 (ID: 6406531045498)

Question 33 :
6406531045498
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : L2,Y1,L3,W3

![image q0039 #4](../images/q0039/q0039_p275_04.png)


[40] Source: 06_BUNDLE 21_paper_4.pdf | Q#34 (ID: 6406531045499)

Question 34 :
6406531045499

<!-- page 276 -->

Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS,
BRACKETS
OR
EXTRANEOUS
CHARACTERS.
Answer
format:
Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0040 #1](../images/q0040/q0040_p276_01.png)


[41] Source: 07_BUNDLE 24_paper_1.pdf | Q#32 (ID: 640653904133)

Question 32 : 640653904133
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,

<!-- page 277 -->

arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in

the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

![image q0041 #1](../images/q0041/q0041_p277_01.png)


[42] Source: 07_BUNDLE 24_paper_1.pdf | Q#33 (ID: 640653904134)

Question 33 :
640653904134
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 278 -->

![image q0042 #2](../images/q0042/q0042_p278_02.png)


[43] Source: 07_BUNDLE 24_paper_1.pdf | Q#34 (ID: 640653904135)

Question 34 :
640653904135
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : L5,L6,W1,L1

![image q0043 #4](../images/q0043/q0043_p278_04.png)


[44] Source: 07_BUNDLE 24_paper_2.pdf | Q#32 (ID: 640653907233)

<!-- page 279 -->

Question 32 : 640653907233
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2,Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2,Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the given sub-questions. Choose a suitable edge and junction order for solving
the problems.

![image q0044 #2](../images/q0044/q0044_p279_02.png)


[45] Source: 07_BUNDLE 24_paper_2.pdf | Q#33 (ID: 640653907234)

Question 33 :
640653907234
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS.
Answer (Alphanumeric):

<!-- page 280 -->

Answer
Accepted Answer : L4,L2,W2,T3

![image q0045 #1](../images/q0045/q0045_p280_01.png)


[46] Source: 07_BUNDLE 24_paper_2.pdf | Q#34 (ID: 640653907235)

Question 34 :
640653907235
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS.
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 281 -->

![image q0046 #1](../images/q0046/q0046_p281_01.png)


[47] Source: 07_BUNDLE 24_paper_3.pdf | Q#32 (ID: 640653906794)

Question 32 : 640653906794
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2,Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2,Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the given sub-questions. Choose a suitable edge and junction order for solving
the problems.

<!-- page 282 -->

![image q0047 #3](../images/q0047/q0047_p282_03.png)


[48] Source: 07_BUNDLE 24_paper_3.pdf | Q#33 (ID: 640653906795)

Question 33 :
640653906795
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS.
Answer (Alphanumeric):
Answer
Accepted Answer : L4,L2,W2,T3

![image q0048 #2](../images/q0048/q0048_p282_02.png)


[49] Source: 07_BUNDLE 24_paper_3.pdf | Q#34 (ID: 640653906796)

<!-- page 283 -->

Question 34 :
640653906796
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS.
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0049 #1](../images/q0049/q0049_p283_01.png)


[50] Source: 07_BUNDLE 24_paper_4.pdf | Q#32 (ID: 640653907791)

Question 32 : 640653907791
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in

<!-- page 284 -->

the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

![image q0050 #1](../images/q0050/q0050_p284_01.png)


[51] Source: 07_BUNDLE 24_paper_4.pdf | Q#33 (ID: 640653907792)

Question 33 :
640653907792
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 285 -->

![image q0051 #2](../images/q0051/q0051_p285_02.png)


[52] Source: 07_BUNDLE 24_paper_4.pdf | Q#34 (ID: 640653907793)

Question 34 :
640653907793
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : L5,L6,W1,L1

![image q0052 #2](../images/q0052/q0052_p285_02.png)


[53] Source: 08_BUNDLE 19_paper_3.pdf | Q#32 (ID: 640653821162)

<!-- page 286 -->

Question 32 : 640653821162
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[54] Source: 08_BUNDLE 19_paper_3.pdf | Q#33 (ID: 640653821163)

Question 33 :
640653821163
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[55] Source: 08_BUNDLE 19_paper_3.pdf | Q#34 (ID: 640653821164)

Question 34 :
640653821164
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : W3,Y3,L5,T4

<!-- page 287 -->

[56] Source: 08_BUNDLE 19_paper_4.pdf | Q#32 (ID: 640653820781)

Question 32 : 640653820781
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in

the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

![image q0056 #1](../images/q0056/q0056_p287_01.png)


[57] Source: 08_BUNDLE 19_paper_4.pdf | Q#33 (ID: 640653820782)

Question 33 :
640653820782
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,

<!-- page 288 -->

DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0057 #2](../images/q0057/q0057_p288_02.png)


[58] Source: 08_BUNDLE 19_paper_4.pdf | Q#34 (ID: 640653820783)

Question 34 :
640653820783
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: Y9,T9,W9,L9
Answer (Alphanumeric):
Answer
Accepted Answer : W3,Y3,L5,T4

<!-- page 289 -->

![image q0058 #2](../images/q0058/q0058_p289_02.png)


[59] Source: 09_BUNDLE 10_paper_2.pdf | Q#32 (ID: 640653696539)

Question 32 : 640653696539
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.

CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[60] Source: 09_BUNDLE 10_paper_2.pdf | Q#33 (ID: 640653696540)

Question 33 :
640653696540
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):

<!-- page 290 -->

Answer
Accepted Answer : Y1,W1,Y3,W2

![image q0060 #2](../images/q0060/q0060_p290_02.png)


[61] Source: 09_BUNDLE 10_paper_2.pdf | Q#34 (ID: 640653696541)

Question 34 :
640653696541
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 291 -->

![image q0061 #1](../images/q0061/q0061_p291_01.png)


[62] Source: 09_BUNDLE 10_paper_3.pdf | Q#32 (ID: 640653696134)

Question 32 : 640653696134
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.

CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[63] Source: 09_BUNDLE 10_paper_3.pdf | Q#33 (ID: 640653696135)

Question 33 :
640653696135
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

<!-- page 292 -->

Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,Y3,W2

![image q0063 #3](../images/q0063/q0063_p292_03.png)


[64] Source: 09_BUNDLE 10_paper_3.pdf | Q#34 (ID: 640653696136)

Question 34 :
640653696136
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 293 -->

![image q0064 #3](../images/q0064/q0064_p293_03.png)


[65] Source: 09_BUNDLE 10_paper_4.pdf | Q#32 (ID: 640653698887)

Question 32 : 640653698887
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.

CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[66] Source: 09_BUNDLE 10_paper_4.pdf | Q#33 (ID: 640653698888)

Question 33 :
640653698888
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

<!-- page 294 -->

Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,Y3,W2

![image q0066 #1](../images/q0066/q0066_p294_01.png)


[67] Source: 09_BUNDLE 10_paper_4.pdf | Q#34 (ID: 640653698889)

Question 34 :
640653698889
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 295 -->

![image q0067 #2](../images/q0067/q0067_p295_02.png)


[68] Source: 09_BUNDLE 10_paper_5.pdf | Q#32 (ID: 640653698494)

Question 32 : 640653698494
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.

CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[69] Source: 09_BUNDLE 10_paper_5.pdf | Q#33 (ID: 640653698495)

Question 33 :
640653698495
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

<!-- page 296 -->

Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,Y3,W2

![image q0069 #1](../images/q0069/q0069_p296_01.png)


[70] Source: 09_BUNDLE 10_paper_5.pdf | Q#34 (ID: 640653698496)

Question 34 :
640653698496
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.

Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: L9,Y9,T9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 297 -->

![image q0070 #3](../images/q0070/q0070_p297_03.png)


[71] Source: 09_BUNDLE 10_paper_6.pdf | Q#32 (ID: 640653699694)

Question 32 : 640653699694
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems. Based on the above data, answer the given subquestions.

[72] Source: 09_BUNDLE 10_paper_6.pdf | Q#33 (ID: 640653699695)

Question 33 :
640653699695
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that

order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,

<!-- page 298 -->

DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,L1,W1

[73] Source: 09_BUNDLE 10_paper_6.pdf | Q#34 (ID: 640653699696)

Question 34 :
640653699696
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Otherwise enter NIL if the drawing has no consistent label assignment.
Enter a comma separated list of junction labels, or enter NIL. NO SPACES, TABS,
DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[74] Source: 09_BUNDLE 10_paper_7.pdf | Q#32 (ID: 640653699281)

Question 32 : 640653699281
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of
trihedral objects
is provided below. The in-plane clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide
constraints on the possible edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of
trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,
use the labels in short
answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of
trihedral objects
is provided below. The in-plane clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide
constraints on the possible edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of
trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,
use the labels in short
answers. Note: A 2D line drawing of trihedral objects is considered to be consistent if all the edges and junctions can
be assigned
labels that are consistent with each other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the 2D line drawings in the sub-questions.
Choose a
suitable edge and junction order for solving the problems. Based on the above data, answer the given subquestions.

<!-- page 299 -->

![image q0074 #1](../images/q0074/q0074_p299_01.png)


[75] Source: 09_BUNDLE 10_paper_7.pdf | Q#33 (ID: 640653699282)

Question 33 : 640653699282
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Otherwise enter NIL if the drawing has no consistent label assignment. Enter a comma
separated
list of junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y1,W1,L1,W1

![image q0075 #1](../images/q0075/q0075_p299_01.png)


<!-- page 300 -->

![image q0075 #2](../images/q0075/q0075_p300_02.png)


[76] Source: 09_BUNDLE 10_paper_7.pdf | Q#34 (ID: 640653699283)

Question 34 : 640653699283
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Otherwise enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Otherwise enter NIL if the drawing has no consistent label assignment. Enter a comma
separated
list of junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format:
X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

<!-- page 301 -->

![image q0076 #1](../images/q0076/q0076_p301_01.png)


![image q0076 #2](../images/q0076/q0076_p301_02.png)


[77] Source: 10_BUNDLE 11_paper_1.pdf | Q#31 (ID: 640653614418)

Question 31 : 640653614418
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.
When required, use the labels in short answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions)
that occur in a 2D line drawing of trihedral objects is provided below. The in-plane
clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide constraints on the possible edge assignments (convex, concave,
arrow) for the edges/lines in 2D line drawings of trihedral objects. The junctions
carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3.

<!-- page 302 -->

When required, use the labels in short answers. Note: A 2D line drawing of
trihedral objects is considered to be consistent if all the edges and junctions can
be assigned labels that are consistent with each other, otherwise the drawing is
considered to be inconsistent and all labels are reset to NIL. Apply a suitable
algorithm to assign consistent labels to edges/junctions in the 2D line drawings in
the sub-questions. Choose a suitable edge and junction order for solving the
problems.

![image q0077 #4](../images/q0077/q0077_p302_04.png)


[78] Source: 10_BUNDLE 11_paper_1.pdf | Q#32 (ID: 640653614419)

Question 32 :
640653614419
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment. Enter a
comma separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

<!-- page 303 -->

![image q0078 #1](../images/q0078/q0078_p303_01.png)


[79] Source: 10_BUNDLE 11_paper_1.pdf | Q#33 (ID: 640653614420)

Question 33 :
640653614420
Total Mark : 1.00 | Type : SA
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing
shown below. Enter the labels of the junctions 1, 2, 3, 4 in the text box, in that
order. Or enter NIL if the drawing has no consistent label assignment. Enter a
comma separated list of junction labels, or enter NIL. NO SPACES, TABS, DOTS,
BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0079 #1](../images/q0079/q0079_p303_01.png)


[80] Source: 10_BUNDLE 11_paper_2.pdf | Q#31 (ID: 640653614048)

Question 31 : 640653614048
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of
trihedral objects
is provided below. The in-plane clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide
constraints on the possible edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of
trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,

<!-- page 304 -->

use the labels in short
answers.
CONSTRAINT SATISFACTION The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing of
trihedral objects
is provided below. The in-plane clockwise/counterclockwise rotations of these junctions are valid as well. These
junctions provide
constraints on the possible edge assignments (convex, concave, arrow) for the edges/lines in 2D line drawings of
trihedral objects.
The junctions carry unique labels: L1, L2, L3, L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required,
use the labels in short
answers. Note: A 2D line drawing of trihedral objects is considered to be consistent if all the edges and junctions can
be assigned
labels that are consistent with each other, otherwise the drawing is considered to be inconsistent and all labels are
reset to NIL.
Apply a suitable algorithm to assign consistent labels to edges/junctions in the 2D line drawings in the sub-questions.
Choose a
suitable edge and junction order for solving the problems.

![image q0080 #1](../images/q0080/q0080_p304_01.png)


![image q0080 #2](../images/q0080/q0080_p304_02.png)


[81] Source: 10_BUNDLE 11_paper_2.pdf | Q#32 (ID: 640653614049)

Question 32 : 640653614049
Total Mark : 1.00 | Type : SA

<!-- page 305 -->

Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.
Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of
junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,W1,L1,W1

![image q0081 #2](../images/q0081/q0081_p305_02.png)


![image q0081 #3](../images/q0081/q0081_p305_03.png)


[82] Source: 10_BUNDLE 11_paper_2.pdf | Q#33 (ID: 640653614050)

Question 33 : 640653614050
Total Mark : 1.00 | Type : SA

Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment.

<!-- page 306 -->

Assign consistent labels to all the edges and junctions in the 2D line drawing shown below. Enter the labels of the
junctions 1, 2, 3,
4 in the text box, in that order. Or enter NIL if the drawing has no consistent label assignment. Enter a comma
separated list of
junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0082 #3](../images/q0082/q0082_p306_03.png)


![image q0082 #4](../images/q0082/q0082_p306_04.png)


[83] Source: 11_BUNDLE 22_paper_1.pdf | Q#31 (ID: 640653565058)

Question 31 : 640653565058
Total Mark : 0.00 | Type : COMPREHENSION
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects. The junctions carry unique labels: L1, L2, L3,
L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required, use the labels in

<!-- page 307 -->

short answers.
CONSTRAINT SATISFACTION
The set of junctions (L, W, Y and T type junctions) that occur in a 2D line drawing
of trihedral objects is provided below. The in-plane clockwise/counterclockwise
rotations of these junctions are valid as well. These junctions provide constraints
on the possible edge assignments (convex, concave, arrow) for the edges/lines in
2D line drawings of trihedral objects. The junctions carry unique labels: L1, L2, L3,

L4, L5, L6, T1, T2, T3, T4, W1, W2, W3, Y1, Y2, Y3. When required, use the labels in
short answers. Apply a suitable algorithm to assign labels to edges/junctions in
the 2D line drawings given in the sub-questions, process the edges and junctions
in any order you see fit. Note: A 2D line drawing of trihedral objects is valid if and
only if all the edges and junctions in the drawing are assigned consistent labels,
otherwise the drawing is inconsistent and all labels are reset to NIL. Based on the
above data, answer the given subquestions.

![image q0083 #1](../images/q0083/q0083_p307_01.png)


[84] Source: 11_BUNDLE 22_paper_1.pdf | Q#32 (ID: 640653565059)

Question 32 :
640653565059
Total Mark : 1.00 | Type : SA
For the 2D line drawing, assign consistent labels to all edges and junctions. Enter
the labels of the junctions 1, 2, 3, 4 in the text box, in that order. Or enter NIL if the
drawing has no consistent label assignment.
For the 2D line drawing, assign consistent labels to all edges and junctions. Enter
the labels of the junctions 1, 2, 3, 4 in the text box, in that order. Or enter NIL if the
drawing has no consistent label assignment. Enter a comma separated list of
junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : Y3,L5,L4,T3

<!-- page 308 -->

![image q0084 #1](../images/q0084/q0084_p308_01.png)


[85] Source: 11_BUNDLE 22_paper_1.pdf | Q#33 (ID: 640653565060)

Question 33 :
640653565060
Total Mark : 1.00 | Type : SA
For the 2D line drawing, assign consistent labels to all edges and junctions. Enter
the labels of the junctions 1, 2, 3, 4 in the text box, in that order. Or enter NIL if the
drawing has no consistent label assignment.
For the 2D line drawing, assign consistent labels to all edges and junctions. Enter
the labels of the junctions 1, 2, 3, 4 in the text box, in that order. Or enter NIL if the
drawing has no consistent label assignment. Enter a comma separated list of
junction labels, or enter NIL. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: X9,Y9,Z9,W9
Answer (Alphanumeric):
Answer
Accepted Answer : NIL

![image q0085 #2](../images/q0085/q0085_p308_02.png)


<!-- page 309 -->

11. Classical Planning (FSSP / BSSP & Multiarm Blocks World) (111

Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#22 (ID: 6406532280144)

Question 22 :
6406532280144
Total Mark : 1.00 | Type : SA
Find the applicable actions in layer k+1? Enter one of the applicable actions in the
text box. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : Putdown(A)

![image q0001 #3](../images/q0001/q0001_p309_03.png)


[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#24 (ID: 6406532280146)

Question 24 : 6406532280146
Total Mark : 1.00 | Type : SA
AUTOMATED PLANNING Consider a planning problem in the multiarm blocks-
world domain, with 2^(k^2) blocks and k^2 arms, for k greater than 5, where
multiple empty arms cannot simultaneously pick up (respectively, unstack) the
same block, and multiple arms holding different blocks cannot simultaneously
stack on the same block, but multiple arms can simultaneously perform
independent tasks. Extend the operators in single-arm case to multiarm case by
adding an arm parameter. In the multiarm case, Pickup(n,X) and Unstack(n,X,Y)
actions will delete clear(X), and Putdown(n,X) and Stack(n,X,Y) actions will add
clear(X). The start state which is a valid state is not given to us. The goal state has
all the blocks as a single tower resting on the table. Compute the worst case
makespan. Give a precise and concise answer. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2^((k^2)+1)

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#22 (ID: 6406532265744)

Question 22 :
6406532265744

<!-- page 310 -->

Total Mark : 1.00 | Type : SA
Find the applicable actions in layer k+1? Enter one of the applicable actions in the
text box. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : Putdown(A)

![image q0003 #5](../images/q0003/q0003_p310_05.png)


[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#24 (ID: 6406532265746)

Question 24 : 6406532265746
Total Mark : 1.00 | Type : SA
AUTOMATED PLANNING Consider a planning problem in the multiarm blocks-
world domain, with 2^(2^k) blocks and 2^k arms, for k greater than 5, where
multiple empty arms cannot simultaneously pick up (respectively, unstack) the
same block, and multiple arms holding different blocks cannot simultaneously
stack on the same block, but multiple arms can simultaneously perform
independent tasks. Extend the operators from single-arm case to multiarm case
by adding an arm parameter. In the multiarm case, Pickup(n,X) and Unstack(n,X,Y)
actions will delete clear(X), and Putdown(n,X) and Stack(n,X,Y) actions will add
clear(X). The start state which is a valid state is not given to us. The goal state has
all the blocks as a single tower resting on the table. Compute the worst case
makespan. Give a precise and concise answer. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 2^((2^k)+1)

[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#29 (ID: 6406532126198)

Question 29 : 6406532126198
Total Mark : 0.00 | Type : COMPREHENSION
Allowed : No Group Comprehension Questions : No Question Pattern Type :
NonMatrix AUTOMATED PLANNING 2 The domain description of a Blocks World
with a single one-armed robot is given below.

Consider the following planning problem.
Based on the above data, answer the given subquestions.

<!-- page 311 -->

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#30 (ID: 6406532126199)

Question 30 :
6406532126199
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions for FSSP?
OPTIONS :
Putdown(D)
Stack(A,D)
Stack(D,E)
Stack(D,C)
Unstack(E,B)
Unstack(C,A)

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#31 (ID: 6406532126200)

Question 31 :
6406532126200
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions for BSSP?
OPTIONS :
Putdown(D)
Stack(A,D)
Stack(D,E)
Stack(D,C)
Unstack(E,B)
Unstack(C,A)

[8] Source: 02_BUNDLE 44_paper_2.pdf | Q#29 (ID: 6406532136652)

Question 29 : 6406532136652
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING 2 The domain description of a Blocks World with a single
one-armed robot is given below.

Consider the following planning problem.
Based on the above data, answer the given subquestions.

[9] Source: 02_BUNDLE 44_paper_2.pdf | Q#30 (ID: 6406532136653)

Question 30 :
6406532136653
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions for FSSP?
OPTIONS :
Putdown(C)
Stack(B,C)
Stack(C,D)
Stack(C,E)
Unstack(D,A)
Unstack(E,B)

[10] Source: 02_BUNDLE 44_paper_2.pdf | Q#31 (ID: 6406532136654)

Question 31 :
6406532136654
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions for BSSP?
OPTIONS :
Putdown(C)

<!-- page 312 -->

Stack(B,C)
Stack(C,D)
Stack(C,E)
Unstack(D,A)
Unstack(E,B)

[11] Source: 03_BUNDLE 45_paper_1.pdf | Q#28 (ID: 6406531859425)

Question 28 :
6406531859425
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in layer k+1?
OPTIONS :
Putdown(A)
Stack(A,B)
Unstack(A,B)
Unstack(B,C)

[12] Source: 04_BUNDLE 32_paper_1.pdf | Q#28 (ID: 6406531433684)

Question 28 : 6406531433684
Total Mark : 0.00 | Type : COMPREHENSION

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.
Based on the above data, answer the given subquestions.

[13] Source: 04_BUNDLE 32_paper_1.pdf | Q#29 (ID: 6406531433685)

Question 29 :
6406531433685
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

<!-- page 313 -->

![image q0013 #5](../images/q0013/q0013_p313_05.png)


[14] Source: 04_BUNDLE 32_paper_1.pdf | Q#30 (ID: 6406531433686)

Question 30 :
6406531433686
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

[15] Source: 04_BUNDLE 32_paper_2.pdf | Q#28 (ID: 6406531433257)

Question 28 : 6406531433257
Total Mark : 0.00 | Type : COMPREHENSION

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.
Based on the above data, answer the given subquestions.

[16] Source: 04_BUNDLE 32_paper_2.pdf | Q#29 (ID: 6406531433258)

Question 29 :
6406531433258
Total Mark : 1.00 | Type : MSQ

<!-- page 314 -->

Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

![image q0016 #5](../images/q0016/q0016_p314_05.png)


[17] Source: 04_BUNDLE 32_paper_2.pdf | Q#30 (ID: 6406531433259)

Question 30 :
6406531433259
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

[18] Source: 04_BUNDLE 32_paper_3.pdf | Q#28 (ID: 6406531424251)

Question 28 : 6406531424251
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.
Consider the following planning problem.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.

<!-- page 315 -->

Consider the following planning problem.
Based on the above data, answer the given subquestions.

![image q0018 #6](../images/q0018/q0018_p315_06.png)


[19] Source: 04_BUNDLE 32_paper_3.pdf | Q#29 (ID: 6406531424252)

Question 29 : 6406531424252
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

![image q0019 #7](../images/q0019/q0019_p315_07.png)


<!-- page 316 -->

[20] Source: 04_BUNDLE 32_paper_3.pdf | Q#30 (ID: 6406531424253)

Question 30 : 6406531424253
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)

Stack(B,C)

![image q0020 #4](../images/q0020/q0020_p316_04.png)


[21] Source: 04_BUNDLE 32_paper_4.pdf | Q#28 (ID: 6406531423388)

Question 28 : 6406531423388
Total Mark : 0.00 | Type : COMPREHENSION

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the following planning problem.
Based on the above data, answer the given subquestions.

[22] Source: 04_BUNDLE 32_paper_4.pdf | Q#29 (ID: 6406531423389)

Question 29 :
6406531423389
Total Mark : 1.00 | Type : MSQ

<!-- page 317 -->

Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

![image q0022 #1](../images/q0022/q0022_p317_01.png)


[23] Source: 04_BUNDLE 32_paper_4.pdf | Q#30 (ID: 6406531423390)

Question 30 :
6406531423390
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

[24] Source: 05_BUNDLE 27_paper_1.pdf | Q#27 (ID: 6406531250072)

Question 27 : 6406531250072
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.

<!-- page 318 -->

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[25] Source: 05_BUNDLE 27_paper_1.pdf | Q#28 (ID: 6406531250073)

Question 28 :
6406531250073
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0025 #1](../images/q0025/q0025_p318_01.png)


[26] Source: 05_BUNDLE 27_paper_1.pdf | Q#29 (ID: 6406531250074)

Question 29 :
6406531250074
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[27] Source: 05_BUNDLE 27_paper_2.pdf | Q#27 (ID: 6406531249598)

Question 27 : 6406531249598
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.
Consider the planning problem with the following start state and goal description.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

<!-- page 319 -->

[28] Source: 05_BUNDLE 27_paper_2.pdf | Q#28 (ID: 6406531249599)

Question 28 : 6406531249599
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0028 #4](../images/q0028/q0028_p319_04.png)


![image q0028 #5](../images/q0028/q0028_p319_05.png)


[29] Source: 05_BUNDLE 27_paper_2.pdf | Q#29 (ID: 6406531249600)

Question 29 : 6406531249600
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[30] Source: 05_BUNDLE 27_paper_3.pdf | Q#27 (ID: 6406531250748)

Question 27 : 6406531250748
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING

<!-- page 320 -->

The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[31] Source: 05_BUNDLE 27_paper_3.pdf | Q#28 (ID: 6406531250749)

Question 28 :
6406531250749
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0031 #2](../images/q0031/q0031_p320_02.png)


[32] Source: 05_BUNDLE 27_paper_3.pdf | Q#29 (ID: 6406531250750)

Question 29 :
6406531250750
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[33] Source: 05_BUNDLE 27_paper_4.pdf | Q#27 (ID: 6406531250353)

Question 27 : 6406531250353
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING

The domain description of a Blocks World with a single one-armed robot is given
below.

<!-- page 321 -->

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[34] Source: 05_BUNDLE 27_paper_4.pdf | Q#28 (ID: 6406531250354)

Question 28 :
6406531250354
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0034 #1](../images/q0034/q0034_p321_01.png)


[35] Source: 05_BUNDLE 27_paper_4.pdf | Q#29 (ID: 6406531250355)

Question 29 :
6406531250355
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[36] Source: 05_BUNDLE 27_paper_5.pdf | Q#27 (ID: 6406531245884)

Question 27 : 6406531245884
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

<!-- page 322 -->

Consider the planning problem with the following start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[37] Source: 05_BUNDLE 27_paper_5.pdf | Q#28 (ID: 6406531245885)

Question 28 :
6406531245885
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0037 #3](../images/q0037/q0037_p322_03.png)


[38] Source: 05_BUNDLE 27_paper_5.pdf | Q#29 (ID: 6406531245886)

Question 29 :
6406531245886
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[39] Source: 05_BUNDLE 27_paper_6.pdf | Q#27 (ID: 6406531245478)

Question 27 : 6406531245478
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

<!-- page 323 -->

Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[40] Source: 05_BUNDLE 27_paper_6.pdf | Q#28 (ID: 6406531245479)

Question 28 :
6406531245479
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

[41] Source: 05_BUNDLE 27_paper_6.pdf | Q#29 (ID: 6406531245480)

Question 29 :
6406531245480
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[42] Source: 05_BUNDLE 27_paper_7.pdf | Q#27 (ID: 6406531251616)

Question 27 : 6406531251616
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
AUTOMATED PLANNING

The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[43] Source: 05_BUNDLE 27_paper_7.pdf | Q#28 (ID: 6406531251617)

Question 28 :
6406531251617
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

[44] Source: 05_BUNDLE 27_paper_7.pdf | Q#29 (ID: 6406531251618)

Question 29 :
6406531251618
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[45] Source: 05_BUNDLE 27_paper_8.pdf | Q#27 (ID: 6406531251159)

Question 27 : 6406531251159
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

<!-- page 324 -->

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
AUTOMATED PLANNING

The domain description of a Blocks World with a single one-armed robot is given
below.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[46] Source: 05_BUNDLE 27_paper_8.pdf | Q#28 (ID: 6406531251160)

Question 28 :
6406531251160
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

[47] Source: 05_BUNDLE 27_paper_8.pdf | Q#29 (ID: 6406531251161)

Question 29 :
6406531251161
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[48] Source: 06_BUNDLE 21_paper_1.pdf | Q#19 (ID: 6406531041222)

Question 19 : 6406531041222
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the following start state and goal description.
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.

Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

[49] Source: 06_BUNDLE 21_paper_1.pdf | Q#20 (ID: 6406531041223)

Question 20 :
6406531041223
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

[50] Source: 06_BUNDLE 21_paper_1.pdf | Q#21 (ID: 6406531041224)

Question 21 :
6406531041224
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?

<!-- page 325 -->

OPTIONS :

[51] Source: 06_BUNDLE 21_paper_2.pdf | Q#19 (ID: 6406531040798)

Question 19 : 6406531040798
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the following start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the following start state and goal description.
Based on the above data, answer the given subquestions.

![image q0051 #3](../images/q0051/q0051_p325_03.png)


[52] Source: 06_BUNDLE 21_paper_2.pdf | Q#20 (ID: 6406531040799)

Question 20 :
6406531040799
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

<!-- page 326 -->

![image q0052 #3](../images/q0052/q0052_p326_03.png)


[53] Source: 06_BUNDLE 21_paper_2.pdf | Q#21 (ID: 6406531040800)

Question 21 :
6406531040800
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[54] Source: 06_BUNDLE 21_paper_3.pdf | Q#19 (ID: 6406531045922)

Question 19 : 6406531045922
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the given start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the given start state and goal description.
Based on the above data, answer the given subquestions.

<!-- page 327 -->

![image q0054 #1](../images/q0054/q0054_p327_01.png)


[55] Source: 06_BUNDLE 21_paper_3.pdf | Q#20 (ID: 6406531045923)

Question 20 :
6406531045923
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

![image q0055 #2](../images/q0055/q0055_p327_02.png)


[56] Source: 06_BUNDLE 21_paper_3.pdf | Q#21 (ID: 6406531045924)

Question 21 :
6406531045924
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[57] Source: 06_BUNDLE 21_paper_4.pdf | Q#19 (ID: 6406531045492)

Question 19 : 6406531045492
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 328 -->

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the given start state and goal description.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. This is the same domain used in the assignments.
Consider the planning problem with the given start state and goal description.
Based on the above data, answer the given subquestions.

![image q0057 #3](../images/q0057/q0057_p328_03.png)


[58] Source: 06_BUNDLE 21_paper_4.pdf | Q#20 (ID: 6406531045493)

Question 20 :
6406531045493
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

<!-- page 329 -->

![image q0058 #3](../images/q0058/q0058_p329_03.png)


[59] Source: 06_BUNDLE 21_paper_4.pdf | Q#21 (ID: 6406531045494)

Question 21 :
6406531045494
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

[60] Source: 07_BUNDLE 24_paper_1.pdf | Q#28 (ID: 640653904129)

Question 28 :
640653904129
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,B)
Unstack(C,A)
Pickup(E)
Pickup(A)
Stack(B,A)
Stack(A,C)

<!-- page 330 -->

![image q0060 #3](../images/q0060/q0060_p330_03.png)


[61] Source: 07_BUNDLE 24_paper_1.pdf | Q#29 (ID: 640653904130)

Question 29 :
640653904130
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,B)

Unstack(C,A)
Pickup(E)
Pickup(A)
Stack(B,A)
Stack(A,C)

![image q0061 #2](../images/q0061/q0061_p330_02.png)


[62] Source: 07_BUNDLE 24_paper_2.pdf | Q#27 (ID: 640653907228)

<!-- page 331 -->

Question 27 : 640653907228
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.
Based on the above data, answer the given subquestions.

[63] Source: 07_BUNDLE 24_paper_2.pdf | Q#28 (ID: 640653907229)

Question 28 :
640653907229
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

[64] Source: 07_BUNDLE 24_paper_2.pdf | Q#29 (ID: 640653907230)

Question 29 :
640653907230
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)

Stack(A,B)
Stack(B,C)

[65] Source: 07_BUNDLE 24_paper_3.pdf | Q#27 (ID: 640653906789)

Question 27 : 640653906789
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.
Based on the above data, answer the given subquestions.

[66] Source: 07_BUNDLE 24_paper_3.pdf | Q#28 (ID: 640653906790)

Question 28 :
640653906790
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)

<!-- page 332 -->

Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)
Stack(A,B)
Stack(B,C)

[67] Source: 07_BUNDLE 24_paper_3.pdf | Q#29 (ID: 640653906791)

Question 29 :
640653906791
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,A)
Unstack(E,B)
Pickup(C)
Pickup(A)

Stack(A,B)
Stack(B,C)

[68] Source: 07_BUNDLE 24_paper_4.pdf | Q#28 (ID: 640653907787)

Question 28 :
640653907787
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Unstack(D,B)
Unstack(C,A)
Pickup(E)
Pickup(A)
Stack(B,A)
Stack(A,C)

![image q0068 #1](../images/q0068/q0068_p332_01.png)


<!-- page 333 -->

[69] Source: 07_BUNDLE 24_paper_4.pdf | Q#29 (ID: 640653907788)

Question 29 :
640653907788
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(D)
Unstack(D,B)

Unstack(C,A)
Pickup(E)
Pickup(A)
Stack(B,A)
Stack(A,C)

![image q0069 #2](../images/q0069/q0069_p333_02.png)


[70] Source: 08_BUNDLE 19_paper_1.pdf | Q#27 (ID: 640653815692)

Question 27 : 640653815692
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

[71] Source: 08_BUNDLE 19_paper_1.pdf | Q#28 (ID: 640653815693)

Question 28 :
640653815693
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Stack(D,C)
Pickup(B)
Stack(D,A)
Stack(A,C)

<!-- page 334 -->

![image q0071 #1](../images/q0071/q0071_p334_01.png)


[72] Source: 08_BUNDLE 19_paper_1.pdf | Q#29 (ID: 640653815694)

Question 29 :
640653815694
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup(B)
Putdown(D)
Unstack(B,E)

Stack(D,C)
Stack(D,A)

![image q0072 #3](../images/q0072/q0072_p334_03.png)


[73] Source: 08_BUNDLE 19_paper_2.pdf | Q#27 (ID: 640653815299)

Question 27 : 640653815299
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 335 -->

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

[74] Source: 08_BUNDLE 19_paper_2.pdf | Q#28 (ID: 640653815300)

Question 28 :
640653815300
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Stack(D,C)
Pickup(B)
Stack(D,A)
Stack(A,C)

[75] Source: 08_BUNDLE 19_paper_2.pdf | Q#29 (ID: 640653815301)

Question 29 :
640653815301
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?

OPTIONS :
Pickup(B)
Putdown(D)
Unstack(B,E)
Stack(D,C)
Stack(D,A)

[76] Source: 08_BUNDLE 19_paper_3.pdf | Q#27 (ID: 640653821157)

Question 27 : 640653821157
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

[77] Source: 08_BUNDLE 19_paper_3.pdf | Q#28 (ID: 640653821158)

Question 28 :
640653821158
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Stack(D,C)
Pickup(B)
Stack(D,A)
Stack(A,C)

<!-- page 336 -->

![image q0077 #5](../images/q0077/q0077_p336_05.png)


[78] Source: 08_BUNDLE 19_paper_3.pdf | Q#29 (ID: 640653821159)

Question 29 :
640653821159
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup(B)
Putdown(D)
Unstack(B,E)

Stack(D,C)
Stack(D,A)

![image q0078 #2](../images/q0078/q0078_p336_02.png)


[79] Source: 08_BUNDLE 19_paper_4.pdf | Q#27 (ID: 640653820776)

Question 27 : 640653820776
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 337 -->

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. This is the same domain used in the assignments.

[80] Source: 08_BUNDLE 19_paper_4.pdf | Q#28 (ID: 640653820777)

Question 28 :
640653820777
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(D)
Stack(D,C)
Pickup(B)
Stack(D,A)
Stack(A,C)

![image q0080 #3](../images/q0080/q0080_p337_03.png)


[81] Source: 08_BUNDLE 19_paper_4.pdf | Q#29 (ID: 640653820778)

Question 29 :
640653820778
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup(B)
Putdown(D)
Unstack(B,E)

Stack(D,C)
Stack(D,A)

<!-- page 338 -->

![image q0081 #4](../images/q0081/q0081_p338_04.png)


[82] Source: 09_BUNDLE 10_paper_1.pdf | Q#27 (ID: 640653701408)

Question 27 : 640653701408
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

![image q0082 #5](../images/q0082/q0082_p338_05.png)


[83] Source: 09_BUNDLE 10_paper_1.pdf | Q#28 (ID: 640653701409)

<!-- page 339 -->

Question 28 :
640653701409
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

![image q0083 #2](../images/q0083/q0083_p339_02.png)


[84] Source: 09_BUNDLE 10_paper_1.pdf | Q#29 (ID: 640653701410)

Question 29 :
640653701410
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

[85] Source: 09_BUNDLE 10_paper_2.pdf | Q#27 (ID: 640653696534)

Question 27 : 640653696534
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

<!-- page 340 -->

![image q0085 #3](../images/q0085/q0085_p340_03.png)


[86] Source: 09_BUNDLE 10_paper_2.pdf | Q#28 (ID: 640653696535)

Question 28 :
640653696535
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

![image q0086 #1](../images/q0086/q0086_p340_01.png)


[87] Source: 09_BUNDLE 10_paper_2.pdf | Q#29 (ID: 640653696536)

Question 29 :
640653696536

<!-- page 341 -->

Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

[88] Source: 09_BUNDLE 10_paper_3.pdf | Q#27 (ID: 640653696129)

Question 27 : 640653696129
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

![image q0088 #2](../images/q0088/q0088_p341_02.png)


[89] Source: 09_BUNDLE 10_paper_3.pdf | Q#28 (ID: 640653696130)

Question 28 :
640653696130
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

<!-- page 342 -->

![image q0089 #2](../images/q0089/q0089_p342_02.png)


[90] Source: 09_BUNDLE 10_paper_3.pdf | Q#29 (ID: 640653696131)

Question 29 :
640653696131
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

[91] Source: 09_BUNDLE 10_paper_4.pdf | Q#27 (ID: 640653698882)

Question 27 : 640653698882
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

<!-- page 343 -->

![image q0091 #2](../images/q0091/q0091_p343_02.png)


[92] Source: 09_BUNDLE 10_paper_4.pdf | Q#28 (ID: 640653698883)

Question 28 :
640653698883
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

![image q0092 #2](../images/q0092/q0092_p343_02.png)


[93] Source: 09_BUNDLE 10_paper_4.pdf | Q#29 (ID: 640653698884)

Question 29 :
640653698884
Total Mark : 1.00 | Type : MSQ

<!-- page 344 -->

Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

[94] Source: 09_BUNDLE 10_paper_5.pdf | Q#27 (ID: 640653698489)

Question 27 : 640653698489
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

![image q0094 #1](../images/q0094/q0094_p344_01.png)


[95] Source: 09_BUNDLE 10_paper_5.pdf | Q#28 (ID: 640653698490)

Question 28 :
640653698490
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

<!-- page 345 -->

![image q0095 #1](../images/q0095/q0095_p345_01.png)


[96] Source: 09_BUNDLE 10_paper_5.pdf | Q#29 (ID: 640653698491)

Question 29 :
640653698491
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Pickup (R)
Unstack (P,Q)
Stack (R,Q)
Stack (P,R)
Putdown (Q)

[97] Source: 09_BUNDLE 10_paper_6.pdf | Q#27 (ID: 640653699689)

Question 27 : 640653699689
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

<!-- page 346 -->

![image q0097 #4](../images/q0097/q0097_p346_04.png)


[98] Source: 09_BUNDLE 10_paper_6.pdf | Q#28 (ID: 640653699690)

Question 28 :
640653699690
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Unstack (A,B)
Unstack (C,D)
Putdown (B)
Stack (C,B)
Stack (A,C)

[99] Source: 09_BUNDLE 10_paper_6.pdf | Q#29 (ID: 640653699691)

Question 29 :
640653699691
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Unstack (A,B)

Unstack (C,D)
Putdown (B)
Stack (C,B)
Stack (A,C)

[100] Source: 09_BUNDLE 10_paper_7.pdf | Q#27 (ID: 640653699276)

Question 27 : 640653699276
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
Consider the
planning problem with the following start state and goal description.

AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
Consider the

<!-- page 347 -->

planning problem with the following start state and goal description. Based on the above data, answer the given
subquestions.

![image q0100 #1](../images/q0100/q0100_p347_01.png)


[101] Source: 09_BUNDLE 10_paper_7.pdf | Q#28 (ID: 640653699277)

Question 28 : 640653699277
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Unstack (A,B)
Unstack (C,D)
Putdown (B)
Stack (C,B)
Stack (A,C)

![image q0101 #3](../images/q0101/q0101_p347_03.png)


[102] Source: 09_BUNDLE 10_paper_7.pdf | Q#29 (ID: 640653699278)

<!-- page 348 -->

Question 29 : 640653699278
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Unstack (A,B)
Unstack (C,D)
Putdown (B)
Stack (C,B)
Stack (A,C)

![image q0102 #1](../images/q0102/q0102_p348_01.png)


[103] Source: 10_BUNDLE 11_paper_1.pdf | Q#26 (ID: 640653614413)

Question 26 : 640653614413
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below.
AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description.

AUTOMATED PLANNING The domain description of a Blocks World with a single
one-armed robot is given below. Consider the planning problem with the following
start state and goal description. Based on the above data, answer the given
subquestions.

<!-- page 349 -->

![image q0103 #2](../images/q0103/q0103_p349_02.png)


[104] Source: 10_BUNDLE 11_paper_1.pdf | Q#27 (ID: 640653614414)

Question 27 :
640653614414
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(A)
Stack(A,B)
Stack(B,C)
Stack(A,D)
Stack(D,A)

![image q0104 #1](../images/q0104/q0104_p349_01.png)


[105] Source: 10_BUNDLE 11_paper_1.pdf | Q#28 (ID: 640653614415)

Question 28 :
640653614415
Total Mark : 1.00 | Type : MSQ

<!-- page 350 -->

Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(A)
Stack(A,B)
Stack(B,C)
Stack(A,D)
Stack(D,A)

[106] Source: 10_BUNDLE 11_paper_2.pdf | Q#26 (ID: 640653614043)

Question 26 : 640653614043
Total Mark : 0.00 | Type : COMPREHENSION

AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
Consider the
planning problem with the following start state and goal description.
AUTOMATED PLANNING The domain description of a Blocks World with a single one-armed robot is given below.
Consider the
planning problem with the following start state and goal description. Based on the above data, answer the given
subquestions.

[107] Source: 10_BUNDLE 11_paper_2.pdf | Q#27 (ID: 640653614044)

Question 27 : 640653614044
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :
Putdown(A)
Stack(A,B)
Stack(B,C)
Stack(A,D)

Stack(D,A)

![image q0107 #1](../images/q0107/q0107_p350_01.png)


<!-- page 351 -->

![image q0107 #2](../images/q0107/q0107_p351_02.png)


[108] Source: 10_BUNDLE 11_paper_2.pdf | Q#28 (ID: 640653614045)

Question 28 : 640653614045
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :
Putdown(A)
Stack(A,B)
Stack(B,C)
Stack(A,D)
Stack(D,A)

[109] Source: 11_BUNDLE 22_paper_1.pdf | Q#26 (ID: 640653565053)

Question 26 : 640653565053
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below.

AUTOMATED PLANNING
The domain description of a Blocks World with a single one-armed robot is given
below. Based on the above data, answer the given subquestions.

[110] Source: 11_BUNDLE 22_paper_1.pdf | Q#27 (ID: 640653565054)

Question 27 :
640653565054
Total Mark : 1.00 | Type : MSQ
Which of the following are applicable actions in the start state?
OPTIONS :

[111] Source: 11_BUNDLE 22_paper_1.pdf | Q#28 (ID: 640653565055)

Question 28 :
640653565055
Total Mark : 1.00 | Type : MSQ
Which of the following are relevant actions in the goal state?
OPTIONS :

<!-- page 352: no text or images -->

<!-- page 353 -->

12. Goal Stack Planning (GSP) (4 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#18 (ID: 6406532280140)

Question 18 : 6406532280140
Total Mark : 0.00 | Type : COMPREHENSION
GOAL STACK PLANNING The domain description of Blocks World with a single
one-armed robot is given below.

Tie-breaker 1: Treat the goal description, preconditions and effects as lists that
are accessed from left to right. Tie-breaker 2: When list elements are pushed one
by one to a stack, the last element in the list will be at the top of the stack. The
GSP stack shown below grows downwards, so the last line is the top of the stack,
it shows the first three actions pushed and no other action has been
pushed/popped yet, and the plan is currently empty.
Analyze the stack, determine the three actions and then answer the sub-
questions.

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#19 (ID: 6406532280141)

Question 19 :
6406532280141
Total Mark : 1.00 | Type : SA
After ACTION-2 is pushed to the stack, determine the propositions in the current
state that caused ACTION-3 to be pushed to the stack. Enter those propositions
(in sorted order) in the text box. Enter NIL or enter a comma separated list of
propositions in alphabetical order. NO SPACES, TABS OR EXTRANEOUS
CHARACTERS. Answer format: armEmpty,clear(X),holding(X),on(X,Y),onTable(X)
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : clear(B),on(B,D)

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#18 (ID: 6406532265740)

Question 18 : 6406532265740
Total Mark : 0.00 | Type : COMPREHENSION
GOAL STACK PLANNING The domain description of Blocks World with a single
one-armed robot is given below.

Tie-breaker 1: Treat the goal description, preconditions and effects as lists that
are accessed from left to right. Tie-breaker 2: When list elements are pushed one
by one to a stack, the last element in the list will be at the top of the stack. The
GSP stack shown below grows downwards, so the last line is the top of the stack,
it shows the first three actions pushed and no other action has been
pushed/popped yet, and the plan is currently empty.
Analyze the stack, determine the three actions and then answer the sub-
questions.

<!-- page 354 -->

![image q0003 #6](../images/q0003/q0003_p354_06.png)


[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#19 (ID: 6406532265741)

Question 19 :
6406532265741
Total Mark : 1.00 | Type : SA
After ACTION-2 is pushed to the stack, determine the propositions in the current
state that caused ACTION-3 to be pushed to the stack. Enter those propositions
(in sorted order) in the text box. Enter NIL or enter a comma separated list of
propositions in alphabetical order. NO SPACES, TABS OR EXTRANEOUS
CHARACTERS. Answer format: armEmpty,clear(X),holding(X),on(X,Y),onTable(X)
Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : clear(D),on(D,C)

![image q0004 #5](../images/q0004/q0004_p354_05.png)


<!-- page 355 -->

![image q0004 #6](../images/q0004/q0004_p355_06.png)


<!-- page 356 -->

13. GraphPlan (Planning Graphs) (91 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#21 (ID: 6406532280143)

Question 21 : 6406532280143
Total Mark : 0.00 | Type : COMPREHENSION
GRAPH-PLAN The domain description of Blocks World with a single one-armed
robot is given below.
The GraphPlan algorithm is in flight constructing the planning graph (P0, A1, P1,
A2, P2, ...); the propositions and mutex pairs in k-th propositional layer (Pk) are
provided.

Based on the above data, answer the given subquestions.

![image q0001 #4](../images/q0001/q0001_p356_04.png)


[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#25 (ID: 6406532280147)

Question 25 : 6406532280147
Total Mark : 1.00 | Type : SA

Given a valid planning problem, under what conditions will GraphPlan return a
valid plan? Give a precise and concise answer. NOTE: Your answer should not
exceed 64 words. Max Word Count : 64 Min Word Count : 0 Highlight min word :
Yes Single Line Response : No Number of Rows : 10 Number Of Columns : 70
Answer (Alphanumeric):
Answer
Accepted Answer :

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#26 (ID: 6406532280148)

Question 26 : 6406532280148
Total Mark : 1.00 | Type : MCQ
Can GraphPlan solve the Sussman anomaly?
OPTIONS :
Yes
No
It cannot because GraphPlan is not allowed to delete propositions in the new layers.
It can, but GraphPlan will take time proportional to the age of the universe.

<!-- page 357 -->

[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#21 (ID: 6406532265743)

Question 21 : 6406532265743
Total Mark : 0.00 | Type : COMPREHENSION
GRAPH-PLAN The domain description of Blocks World with a single one-armed
robot is given below.

The GraphPlan algorithm is in flight constructing the planning graph (P0, A1, P1,
A2, P2, ...); the propositions and mutex pairs in k-th propositional layer (Pk) are
provided.
Based on the above data, answer the given subquestions.

[5] Source: 01_BUNDLE 54_paper_2.pdf | Q#25 (ID: 6406532265747)

Question 25 : 6406532265747
Total Mark : 1.00 | Type : SA

Given a planning problem, under what conditions will GraphPlan report that a plan
does not exist? Give a precise and concise answer. NOTE: Your answer should not
exceed 64 words. Max Word Count : 64 Min Word Count : 0 Highlight min word :
Yes Single Line Response : No Number of Rows : 10 Number Of Columns : 70
Answer (Alphanumeric):
Answer
Accepted Answer :

[6] Source: 01_BUNDLE 54_paper_2.pdf | Q#26 (ID: 6406532265748)

Question 26 : 6406532265748
Total Mark : 1.00 | Type : MCQ
Can GraphPlan solve the Sussman anomaly?
OPTIONS :
Yes
No
It cannot because GraphPlan is not allowed to delete propositions in the new layers.
It can, but GraphPlan will take time proportional to the age of the universe.

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#27 (ID: 6406532126196)

Question 27 :
6406532126196
Total Mark : 1.00 | Type : MSQ
In planning graphs constructed by GraphPlan, actions a and b in layer n are mutex
__________ .
OPTIONS :
if P in pre(a) and Q in pre(b) are mutex
if P is in pre(a), in del-effects(a), in pre(b) and also in del-effects(b)
only if every P in pre(a) is also present in del-effects(b)
only if every P in add-effects(a) is also present in del-effects(b)

[8] Source: 02_BUNDLE 44_paper_1.pdf | Q#28 (ID: 6406532126197)

Question 28 :
6406532126197
Total Mark : 1.00 | Type : MSQ
In planning graphs constructed by GraphPlan, which of the following are true?
OPTIONS :
If propositions P and Q are non mutex in layer zero then it will remain non mutex in all
future layers.

If propositions P and Q are non mutex in a layer n then it will remain non mutex in all

<!-- page 358 -->

future layers.
If propositions P and Q are non mutex in a layer n then it can become mutex in a future
layer.
None of these.

[9] Source: 02_BUNDLE 44_paper_1.pdf | Q#32 (ID: 6406532126201)

Question 32 :
6406532126201
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in layer 1?
OPTIONS :
Stack(D,E) and nop for armEmpty
Stack(D,E) and nop for clear(C)
Stack(D,E) and nop for holding(D)
Stack(D,E) and Putdown(D)

[10] Source: 02_BUNDLE 44_paper_1.pdf | Q#33 (ID: 6406532126202)

Question 33 :
6406532126202
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in layer
1?
OPTIONS :
armEmpty and clear(C)
armEmpty and holding(D)
on(D,E) and clear(C)
on(D,E) and onTable(D)

[11] Source: 02_BUNDLE 44_paper_1.pdf | Q#34 (ID: 6406532126203)

Question 34 :
6406532126203
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are applicable actions in layer 2?
OPTIONS :
Pickup(D)
Putdown(C)
Unstack(E,B)
Unstack(C,A)

[12] Source: 02_BUNDLE 44_paper_1.pdf | Q#36 (ID: 6406532126205)

Question 36 :
6406532126205
Total Mark : 1.00 | Type : SA
For the given planning problem, the length of the plan found by GraphPlan is
__________ . Enter an integer or enter NIL if GraphPlan cannot find a plan. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12 Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : 5

[13] Source: 02_BUNDLE 44_paper_2.pdf | Q#27 (ID: 6406532136650)

<!-- page 359 -->

Question 27 :
6406532136650
Total Mark : 1.00 | Type : MSQ
In planning graphs constructed by GraphPlan, actions a and b in layer n are mutex
__________ .
OPTIONS :
only if every P in pre(a) is mutex with every Q in pre(b)
only if every P in pre(a) is present in del-effects(b)
if P is in pre(a) and also in del-effects(b)
if P is in add-effects(a) and also in del-effects(b)

[14] Source: 02_BUNDLE 44_paper_2.pdf | Q#28 (ID: 6406532136651)

Question 28 :
6406532136651
Total Mark : 1.00 | Type : MCQ
In planning graphs constructed by GraphPlan, which of the following are true?
OPTIONS :
If actions A and B are non mutex in a layer n then it will remain non mutex in all future
layers.
If actions A and B are non mutex in a layer n then it can become mutex in some future
layer.
If actions A and B are non mutex in a layer n then it must be mutex in a past layer.
None of these.

[15] Source: 02_BUNDLE 44_paper_2.pdf | Q#32 (ID: 6406532136655)

Question 32 :
6406532136655
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in layer 1?
OPTIONS :
Stack(C,D) and nop for armEmpty
Stack(C,D) and nop for clear(E)
Stack(C,D) and nop for holding(C)
Stack(C,D) and Putdown(C)

[16] Source: 02_BUNDLE 44_paper_2.pdf | Q#33 (ID: 6406532136656)

Question 33 :
6406532136656
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in layer
1?
OPTIONS :
armEmpty and clear(E)
armEmpty and holding(C)
on(C,D) and clear(E)
on(C,D) and onTable(C)

[17] Source: 02_BUNDLE 44_paper_2.pdf | Q#34 (ID: 6406532136657)

Question 34 :
6406532136657
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are applicable actions in layer 2?
OPTIONS :
Pickup(C)
Putdown(C)

<!-- page 360 -->

Unstack(D,A)
Unstack(E,B)

[18] Source: 02_BUNDLE 44_paper_2.pdf | Q#36 (ID: 6406532136659)

Question 36 :
6406532136659
Total Mark : 1.00 | Type : SA
For the given planning problem, the length of the plan found by GraphPlan is
__________ . Enter an integer or enter NIL if GraphPlan cannot find a plan. NO
SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: 12 Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : NIL

[19] Source: 03_BUNDLE 45_paper_1.pdf | Q#24 (ID: 6406531859421)

Question 24 :
6406531859421
Total Mark : 1.00 | Type : MSQ
In planning graphs constructed by GraphPlan, actions a and b in layer n are mutex
__________ .
OPTIONS :
if P in pre(a) and Q in pre(b) are mutex
if P is in pre(a), in del-effects(a), in pre(b) and also in del-effects(b)
if P is in pre(a) and also in del-effects(b)
if P is in add-effects(a) and also in del-effects(b)

[20] Source: 03_BUNDLE 45_paper_1.pdf | Q#25 (ID: 6406531859422)

Question 25 :
6406531859422
Total Mark : 1.00 | Type : MCQ
In planning graphs constructed by GraphPlan, propositions P and Q in layer n are
mutex __________ .
OPTIONS :
if every action pair (a,b) with P in add-effects(a) and Q in add-effects(b) in layer n is
mutex
if at least one action pair (a,b) with P in add-effects(a) and Q in add-effects(b) in layer
n is mutex
none of these

[21] Source: 03_BUNDLE 45_paper_1.pdf | Q#26 (ID: 6406531859423)

Question 26 : 6406531859423
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING 2 The domain description of a Blocks World with a single
one-armed robot is given below.
The GraphPlan algorithm is in mid-flight solving a planning problem, from the
planning graph two consecutive propositional layers (layer k and k+1) are

presented in the figure. Both proposition layers are fully populated (no missing
propositions).
Mutex proposition pairs in layer k are: (on(A,B), holding(A)), (on(A,B), clear(B)),
(armEmpty, clear(B)), (armEmpty, holding(A)). Populate the action layer and mutex
links, then answer the sub-questions.

<!-- page 361 -->

![image q0021 #3](../images/q0021/q0021_p361_03.png)


[22] Source: 03_BUNDLE 45_paper_1.pdf | Q#29 (ID: 6406531859426)

Question 29 :
6406531859426
Total Mark : 1.00 | Type : MSQ
Which of the following are mutex pairs in layer k+1?
OPTIONS :
Putdown(A) and Stack(A,B)
Stack(A,B) and Unstack(A,B)
nop-3 and nop-4

[23] Source: 03_BUNDLE 45_paper_1.pdf | Q#30 (ID: 6406531859427)

Question 30 :
6406531859427
Total Mark : 1.00 | Type : MCQ
armEmpty and clear(B) in layer k+1 are non mutex because __________ .
OPTIONS :

nop-3 and nop-4 are non mutex
PutDown(A) and nop-4 are non mutex
None of these

[24] Source: 04_BUNDLE 32_paper_1.pdf | Q#31 (ID: 6406531433687)

Question 31 :
6406531433687
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

[25] Source: 04_BUNDLE 32_paper_1.pdf | Q#32 (ID: 6406531433688)

Question 32 :
6406531433688

<!-- page 362 -->

Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

![image q0025 #2](../images/q0025/q0025_p362_02.png)


[26] Source: 04_BUNDLE 32_paper_2.pdf | Q#31 (ID: 6406531433260)

Question 31 :
6406531433260
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

[27] Source: 04_BUNDLE 32_paper_2.pdf | Q#32 (ID: 6406531433261)

Question 32 :
6406531433261
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

<!-- page 363 -->

![image q0027 #4](../images/q0027/q0027_p363_04.png)


[28] Source: 04_BUNDLE 32_paper_3.pdf | Q#31 (ID: 6406531424254)

Question 31 : 6406531424254
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

![image q0028 #6](../images/q0028/q0028_p363_06.png)


[29] Source: 04_BUNDLE 32_paper_3.pdf | Q#32 (ID: 6406531424255)

Question 32 : 6406531424255
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer 1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

<!-- page 364 -->

![image q0029 #1](../images/q0029/q0029_p364_01.png)


[30] Source: 04_BUNDLE 32_paper_4.pdf | Q#31 (ID: 6406531423391)

Question 31 :
6406531423391
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

[31] Source: 04_BUNDLE 32_paper_4.pdf | Q#32 (ID: 6406531423392)

Question 32 :
6406531423392
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

<!-- page 365 -->

![image q0031 #3](../images/q0031/q0031_p365_03.png)


[32] Source: 05_BUNDLE 27_paper_1.pdf | Q#30 (ID: 6406531250075)

Question 30 :
6406531250075
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[33] Source: 05_BUNDLE 27_paper_1.pdf | Q#31 (ID: 6406531250076)

Question 31 :
6406531250076
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[34] Source: 05_BUNDLE 27_paper_2.pdf | Q#30 (ID: 6406531249601)

Question 30 : 6406531249601
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[35] Source: 05_BUNDLE 27_paper_2.pdf | Q#31 (ID: 6406531249602)

Question 31 : 6406531249602
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer 1?
OPTIONS :

[36] Source: 05_BUNDLE 27_paper_3.pdf | Q#30 (ID: 6406531250751)

Question 30 :
6406531250751
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[37] Source: 05_BUNDLE 27_paper_3.pdf | Q#31 (ID: 6406531250752)

Question 31 :
6406531250752

<!-- page 366 -->

Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[38] Source: 05_BUNDLE 27_paper_4.pdf | Q#30 (ID: 6406531250356)

Question 30 :
6406531250356
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[39] Source: 05_BUNDLE 27_paper_4.pdf | Q#31 (ID: 6406531250357)

Question 31 :
6406531250357
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[40] Source: 05_BUNDLE 27_paper_5.pdf | Q#30 (ID: 6406531245887)

Question 30 :
6406531245887
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[41] Source: 05_BUNDLE 27_paper_5.pdf | Q#31 (ID: 6406531245888)

Question 31 :
6406531245888
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[42] Source: 05_BUNDLE 27_paper_6.pdf | Q#30 (ID: 6406531245481)

Question 30 :
6406531245481
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[43] Source: 05_BUNDLE 27_paper_6.pdf | Q#31 (ID: 6406531245482)

Question 31 :
6406531245482
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[44] Source: 05_BUNDLE 27_paper_7.pdf | Q#30 (ID: 6406531251619)

Question 30 :
6406531251619
Total Mark : 1.00 | Type : MSQ

<!-- page 367 -->

In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[45] Source: 05_BUNDLE 27_paper_7.pdf | Q#31 (ID: 6406531251620)

Question 31 :
6406531251620
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[46] Source: 05_BUNDLE 27_paper_8.pdf | Q#30 (ID: 6406531251162)

Question 30 :
6406531251162
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[47] Source: 05_BUNDLE 27_paper_8.pdf | Q#31 (ID: 6406531251163)

Question 31 :
6406531251163
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[48] Source: 06_BUNDLE 21_paper_1.pdf | Q#22 (ID: 6406531041225)

Question 22 :
6406531041225
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[49] Source: 06_BUNDLE 21_paper_1.pdf | Q#23 (ID: 6406531041226)

Question 23 :
6406531041226
Total Mark : 1.00 | Type : MSQ

In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[50] Source: 06_BUNDLE 21_paper_2.pdf | Q#22 (ID: 6406531040801)

Question 22 :
6406531040801
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[51] Source: 06_BUNDLE 21_paper_2.pdf | Q#23 (ID: 6406531040802)

Question 23 :
6406531040802
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer

<!-- page 368 -->

1?
OPTIONS :

[52] Source: 06_BUNDLE 21_paper_3.pdf | Q#22 (ID: 6406531045925)

Question 22 :
6406531045925
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[53] Source: 06_BUNDLE 21_paper_3.pdf | Q#23 (ID: 6406531045926)

Question 23 :
6406531045926
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[54] Source: 06_BUNDLE 21_paper_4.pdf | Q#22 (ID: 6406531045495)

Question 22 :
6406531045495
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[55] Source: 06_BUNDLE 21_paper_4.pdf | Q#23 (ID: 6406531045496)

Question 23 :
6406531045496
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[56] Source: 07_BUNDLE 24_paper_1.pdf | Q#30 (ID: 640653904131)

Question 30 :
640653904131
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,B) , Pickup (E)
Unstack(D,B), Unstack(C,A)
Pickup(E), Stack(B,A)
Pickup(E), Stack(A,C)

[57] Source: 07_BUNDLE 24_paper_1.pdf | Q#31 (ID: 640653904132)

Question 31 :
640653904132
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(B),holding (C)
clear(B), clear(A)
clear(E), on(D,B)

<!-- page 369 -->

clear(E), holding(D)

[58] Source: 07_BUNDLE 24_paper_2.pdf | Q#30 (ID: 640653907231)

Question 30 :
640653907231
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

[59] Source: 07_BUNDLE 24_paper_2.pdf | Q#31 (ID: 640653907232)

Question 31 :
640653907232
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

[60] Source: 07_BUNDLE 24_paper_3.pdf | Q#30 (ID: 640653906792)

Question 30 :
640653906792
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(D,A), Pickup(C)
Unstack(D,A), Unstack(E,B)
Pickup(C), Stack(A,B)
Pickup(C), Stack(B,C)

[61] Source: 07_BUNDLE 24_paper_3.pdf | Q#31 (ID: 640653906793)

Question 31 :
640653906793
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(A), holding(E)
clear(A), clear(B)
clear(C), on(D,A)
clear(C), holding(E)

[62] Source: 07_BUNDLE 24_paper_4.pdf | Q#30 (ID: 640653907789)

Question 30 :
640653907789
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?

<!-- page 370 -->

OPTIONS :
Unstack(D,B) , Pickup (E)
Unstack(D,B), Unstack(C,A)
Pickup(E), Stack(B,A)
Pickup(E), Stack(A,C)

[63] Source: 07_BUNDLE 24_paper_4.pdf | Q#31 (ID: 640653907790)

Question 31 :
640653907790
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(B),holding (C)
clear(B), clear(A)
clear(E), on(D,B)

clear(E), holding(D)

[64] Source: 08_BUNDLE 19_paper_1.pdf | Q#30 (ID: 640653815695)

Question 30 :
640653815695
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[65] Source: 08_BUNDLE 19_paper_1.pdf | Q#31 (ID: 640653815696)

Question 31 :
640653815696
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[66] Source: 08_BUNDLE 19_paper_2.pdf | Q#30 (ID: 640653815302)

Question 30 :
640653815302
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[67] Source: 08_BUNDLE 19_paper_2.pdf | Q#31 (ID: 640653815303)

Question 31 :
640653815303
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?

OPTIONS :

[68] Source: 08_BUNDLE 19_paper_3.pdf | Q#30 (ID: 640653821160)

Question 30 :
640653821160
Total Mark : 1.00 | Type : MSQ

<!-- page 371 -->

In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[69] Source: 08_BUNDLE 19_paper_3.pdf | Q#31 (ID: 640653821161)

Question 31 :
640653821161
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[70] Source: 08_BUNDLE 19_paper_4.pdf | Q#30 (ID: 640653820779)

Question 30 :
640653820779
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[71] Source: 08_BUNDLE 19_paper_4.pdf | Q#31 (ID: 640653820780)

Question 31 :
640653820780
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

[72] Source: 09_BUNDLE 10_paper_1.pdf | Q#30 (ID: 640653701411)

Question 30 :
640653701411
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack (P,Q), Pickup (R)
Unstack (P,Q), NOP-ACTION for armEmpty
Pickup (R), NOP-ACTION for onTable (R)
Stack (P,R), Stack (R,Q)
Stack (P,R), Putdown (Q)

[73] Source: 09_BUNDLE 10_paper_1.pdf | Q#31 (ID: 640653701412)

Question 31 :
640653701412
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (Q), armEmpty
holding (P), holding (R)
onTable (R), clear (R)
onTable (R), onTable (Q)

[74] Source: 09_BUNDLE 10_paper_2.pdf | Q#30 (ID: 640653696537)

Question 30 :
640653696537
Total Mark : 1.00 | Type : MSQ

<!-- page 372 -->

In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack (P,Q), Pickup (R)
Unstack (P,Q), NOP-ACTION for armEmpty
Pickup (R), NOP-ACTION for onTable (R)
Stack (P,R), Stack (R,Q)
Stack (P,R), Putdown (Q)

[75] Source: 09_BUNDLE 10_paper_2.pdf | Q#31 (ID: 640653696538)

Question 31 :
640653696538
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (Q), armEmpty
holding (P), holding (R)
onTable (R), clear (R)
onTable (R), onTable (Q)

[76] Source: 09_BUNDLE 10_paper_3.pdf | Q#30 (ID: 640653696132)

Question 30 :
640653696132
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack (P,Q), Pickup (R)
Unstack (P,Q), NOP-ACTION for armEmpty
Pickup (R), NOP-ACTION for onTable (R)
Stack (P,R), Stack (R,Q)
Stack (P,R), Putdown (Q)

[77] Source: 09_BUNDLE 10_paper_3.pdf | Q#31 (ID: 640653696133)

Question 31 :
640653696133
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (Q), armEmpty
holding (P), holding (R)
onTable (R), clear (R)
onTable (R), onTable (Q)

[78] Source: 09_BUNDLE 10_paper_4.pdf | Q#30 (ID: 640653698885)

Question 30 :
640653698885
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack (P,Q), Pickup (R)
Unstack (P,Q), NOP-ACTION for armEmpty
Pickup (R), NOP-ACTION for onTable (R)
Stack (P,R), Stack (R,Q)

<!-- page 373 -->

Stack (P,R), Putdown (Q)

[79] Source: 09_BUNDLE 10_paper_4.pdf | Q#31 (ID: 640653698886)

Question 31 :
640653698886
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (Q), armEmpty
holding (P), holding (R)
onTable (R), clear (R)
onTable (R), onTable (Q)

[80] Source: 09_BUNDLE 10_paper_5.pdf | Q#30 (ID: 640653698492)

Question 30 :
640653698492
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack (P,Q), Pickup (R)
Unstack (P,Q), NOP-ACTION for armEmpty
Pickup (R), NOP-ACTION for onTable (R)
Stack (P,R), Stack (R,Q)
Stack (P,R), Putdown (Q)

[81] Source: 09_BUNDLE 10_paper_5.pdf | Q#31 (ID: 640653698493)

Question 31 :
640653698493
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (Q), armEmpty
holding (P), holding (R)
onTable (R), clear (R)
onTable (R), onTable (Q)

[82] Source: 09_BUNDLE 10_paper_6.pdf | Q#30 (ID: 640653699692)

Question 30 :
640653699692
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(A,B), Unstack(C,D)
Unstack(C,D), NOP-ACTION for armEmpty
Unstack(A,B), NOP-ACTION for on(A,B)
Putdown(B), Stack(C,B)
Stack(A,C), Stack(C,B)

[83] Source: 09_BUNDLE 10_paper_6.pdf | Q#31 (ID: 640653699693)

Question 31 :
640653699693
Total Mark : 1.00 | Type : MSQ

<!-- page 374 -->

In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear (B), armEmpty
holding (A), clear (D)
armEmpty, on (A,B)

on (A,B), on (C,D)

[84] Source: 09_BUNDLE 10_paper_7.pdf | Q#30 (ID: 640653699279)

Question 30 : 640653699279
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Unstack(A,B), Unstack(C,D)

Unstack(C,D), NOP-ACTION for armEmpty
Unstack(A,B), NOP-ACTION for on(A,B)
Putdown(B), Stack(C,B)
Stack(A,C), Stack(C,B)

![image q0084 #2](../images/q0084/q0084_p374_02.png)


[85] Source: 09_BUNDLE 10_paper_7.pdf | Q#31 (ID: 640653699280)

Question 31 : 640653699280
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer 1?
OPTIONS :
clear (B), armEmpty
holding (A), clear (D)
armEmpty, on (A,B)
on (A,B), on (C,D)

<!-- page 375 -->

![image q0085 #4](../images/q0085/q0085_p375_04.png)


[86] Source: 10_BUNDLE 11_paper_1.pdf | Q#29 (ID: 640653614416)

Question 29 :
640653614416
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Stack(A,B), Putdown(A)
Stack(A,D), Putdown(A)
Stack(A,B), Stack(A,D)
Pickup(B), Putdown(A)
Unstack(D,C), Putdown(A)

[87] Source: 10_BUNDLE 11_paper_1.pdf | Q#30 (ID: 640653614417)

Question 30 :
640653614417
Total Mark : 1.00 | Type : MSQ

In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :
clear(B), holding(A)
onTable(B), on(A,B)
onTable(A), on(A,B)
on(A,D), on(A,B)

[88] Source: 10_BUNDLE 11_paper_2.pdf | Q#29 (ID: 640653614046)

Question 29 : 640653614046
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :
Stack(A,B), Putdown(A)
Stack(A,D), Putdown(A)
Stack(A,B), Stack(A,D)
Pickup(B), Putdown(A)
Unstack(D,C), Putdown(A)

<!-- page 376 -->

[89] Source: 10_BUNDLE 11_paper_2.pdf | Q#30 (ID: 640653614047)

Question 30 : 640653614047
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer 1?
OPTIONS :
clear(B), holding(A)
onTable(B), on(A,B)
onTable(A), on(A,B)
on(A,D), on(A,B)

[90] Source: 11_BUNDLE 22_paper_1.pdf | Q#29 (ID: 640653565056)

Question 29 :
640653565056
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex action pairs in Layer 1?
OPTIONS :

[91] Source: 11_BUNDLE 22_paper_1.pdf | Q#30 (ID: 640653565057)

Question 30 :
640653565057
Total Mark : 1.00 | Type : MSQ
In the planning graph, which of the following are mutex proposition pairs in Layer
1?
OPTIONS :

<!-- page 377 -->

14. Rule-Based Expert Systems: Rete Networks (42 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#14 (ID: 6406532280136)

Question 14 : 6406532280136
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classification of properties is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3,
B4 uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers.

For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the given sub-questions.

[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#14 (ID: 6406532265736)

Question 14 : 6406532265736
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classification of properties is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3,
B4 uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers.

Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

[3] Source: 02_BUNDLE 44_paper_1.pdf | Q#21 (ID: 6406532126190)

Question 21 : 6406532126190
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,

B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Note: "attribute
<> x" is true when that attribute exists and its value is not equal to x.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

[4] Source: 02_BUNDLE 44_paper_2.pdf | Q#21 (ID: 6406532136644)

Question 21 : 6406532136644
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Note: "attribute
<> x" is true when that attribute exists and its value is not equal to x.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.

<!-- page 378 -->

For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the given subquestions.

![image q0004 #7](../images/q0004/q0004_p378_07.png)


[5] Source: 03_BUNDLE 45_paper_1.pdf | Q#18 (ID: 6406531859415)

Question 18 : 6406531859415
Total Mark : 0.00 | Type : COMPREHENSION

RULE BASED EXPERT SYSTEMS A Rete Net for classification of vehicles is shown
in the figure. Labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3 uniquely
identify nodes in the network. When required, use the above label ordering to
break ties and to enter short answers.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to WMEs in the Alpha nodes.
For each WME identify its location (node label) in the Rete Net, then prepare the
conflict set for the first Match-Resolve-Execute cycle, then answer the sub-
questions.

![image q0005 #2](../images/q0005/q0005_p378_02.png)


[6] Source: 03_BUNDLE 45_paper_1.pdf | Q#19 (ID: 6406531859416)

Question 19 :
6406531859416

<!-- page 379 -->

Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples occur in the conflict set?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[7] Source: 04_BUNDLE 32_paper_1.pdf | Q#24 (ID: 6406531433680)

Question 24 : 6406531433680
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.

RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts

and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
The sub-questions are based on the first Match-Resolve-Execute cycle.
Determine the locations of the WMEs and compute the conflict set, then answer
the given sub-questions.

![image q0007 #3](../images/q0007/q0007_p379_03.png)


[8] Source: 04_BUNDLE 32_paper_1.pdf | Q#25 (ID: 6406531433681)

<!-- page 380 -->

Question 25 :
6406531433681
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples occur in the conflict set?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[9] Source: 04_BUNDLE 32_paper_2.pdf | Q#24 (ID: 6406531433253)

Question 24 : 6406531433253
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.

RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts

and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
The sub-questions are based on the first Match-Resolve-Execute cycle.
Determine the locations of the WMEs and compute the conflict set, then answer
the given sub-questions.

<!-- page 381 -->

![image q0009 #4](../images/q0009/q0009_p381_04.png)


[10] Source: 04_BUNDLE 32_paper_2.pdf | Q#25 (ID: 6406531433254)

Question 25 :
6406531433254
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples occur in the conflict set?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[11] Source: 04_BUNDLE 32_paper_3.pdf | Q#24 (ID: 6406531424247)

Question 24 : 6406531424247
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is shown in the figure. Here, BoM refers
to Bill-of-
Materials, which is a list of parts and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha nodes; B1,B2,... for beta nodes;
R1,R2,... for rules.

RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is shown in the figure. Here, BoM refers
to Bill-of-
Materials, which is a list of parts and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha nodes; B1,B2,... for beta nodes;
R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by timestamps (sequence numbers). Assume
that WMEs
reside in the appropriate Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is shown in the figure. Here, BoM refers
to Bill-of-
Materials, which is a list of parts and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha nodes; B1,B2,... for beta nodes;
R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by timestamps (sequence numbers). Assume
that WMEs
reside in the appropriate Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
The sub-questions are based on the first Match-Resolve-Execute cycle. Determine the locations of the WMEs and
compute the

<!-- page 382 -->

conflict set, then answer the given sub-questions.

![image q0011 #3](../images/q0011/q0011_p382_03.png)


![image q0011 #4](../images/q0011/q0011_p382_04.png)


[12] Source: 04_BUNDLE 32_paper_3.pdf | Q#25 (ID: 6406531424248)

Question 25 : 6406531424248
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples occur in the conflict set?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

<!-- page 383 -->

![image q0012 #2](../images/q0012/q0012_p383_02.png)


[13] Source: 04_BUNDLE 32_paper_4.pdf | Q#24 (ID: 6406531423384)

Question 24 : 6406531423384
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.

RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts
and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for a rule based system to identify engines, turbines and motors is
shown in the figure. Here, BoM refers to Bill-of-Materials, which is a list of parts

and their quantities needed for assembling a machine.
The nodes in the network are uniquely identified by labels: A1,A2,... for Alpha
nodes; B1,B2,... for beta nodes; R1,R2,... for rules.
The Working Memory contains the following WMEs uniquely identified by
timestamps (sequence numbers). Assume that WMEs reside in the appropriate
Alpha node, and Beta nodes simply point to elements in the ancestor Alpha nodes.
The sub-questions are based on the first Match-Resolve-Execute cycle.
Determine the locations of the WMEs and compute the conflict set, then answer
the given sub-questions.

<!-- page 384 -->

![image q0013 #6](../images/q0013/q0013_p384_06.png)


[14] Source: 04_BUNDLE 32_paper_4.pdf | Q#25 (ID: 6406531423385)

Question 25 :
6406531423385
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples occur in the conflict set?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[15] Source: 05_BUNDLE 27_paper_1.pdf | Q#23 (ID: 6406531250068)

Question 23 : 6406531250068
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the given subquestions.

<!-- page 385 -->

![image q0015 #6](../images/q0015/q0015_p385_06.png)


[16] Source: 05_BUNDLE 27_paper_2.pdf | Q#23 (ID: 6406531249594)

Question 23 : 6406531249594
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ...,
B5 uniquely
identify the nodes in the network. When required, use the above label ordering to break ties and to select the correct
answers.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ...,
B5 uniquely
identify the nodes in the network. When required, use the above label ordering to break ties and to select the correct
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in timestamp order. Assume that WMEs
reside at
appropriate Alpha nodes, and the Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ...,
B5 uniquely
identify the nodes in the network. When required, use the above label ordering to break ties and to select the correct
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in timestamp order. Assume that WMEs
reside at
appropriate Alpha nodes, and the Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the conflict set for the first cycle, then
answer the
given subquestions.

<!-- page 386 -->

![image q0016 #6](../images/q0016/q0016_p386_06.png)


![image q0016 #7](../images/q0016/q0016_p386_07.png)


[17] Source: 05_BUNDLE 27_paper_3.pdf | Q#23 (ID: 6406531250744)

Question 23 : 6406531250744
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the

<!-- page 387 -->

Beta nodes point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the subquestions.

[18] Source: 05_BUNDLE 27_paper_4.pdf | Q#23 (ID: 6406531250349)

Question 23 : 6406531250349
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the subquestions.

[19] Source: 05_BUNDLE 27_paper_5.pdf | Q#23 (ID: 6406531245880)

Question 23 : 6406531245880
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the

<!-- page 388 -->

correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the given subquestions.

![image q0019 #8](../images/q0019/q0019_p388_08.png)


[20] Source: 05_BUNDLE 27_paper_6.pdf | Q#23 (ID: 6406531245474)

Question 23 : 6406531245474
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.

<!-- page 389 -->

When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the given subquestions.

![image q0020 #5](../images/q0020/q0020_p389_05.png)


[21] Source: 05_BUNDLE 27_paper_7.pdf | Q#23 (ID: 6406531251612)

Question 23 : 6406531251612
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.

For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the subquestions.

<!-- page 390 -->

[22] Source: 05_BUNDLE 27_paper_8.pdf | Q#23 (ID: 6406531251155)

Question 23 : 6406531251155
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.

RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network.
When required, use the above label ordering to break ties and to select the
correct answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the subquestions.

[23] Source: 06_BUNDLE 21_paper_1.pdf | Q#28 (ID: 6406531041218)

Question 28 : 6406531041218
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in

timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

<!-- page 391 -->

[24] Source: 06_BUNDLE 21_paper_2.pdf | Q#28 (ID: 6406531040794)

Question 28 : 6406531040794
Total Mark : 0.00 | Type : COMPREHENSION

RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

[25] Source: 06_BUNDLE 21_paper_3.pdf | Q#28 (ID: 6406531045918)

Question 28 : 6406531045918
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.

RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS

A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

<!-- page 392 -->

[26] Source: 06_BUNDLE 21_paper_4.pdf | Q#28 (ID: 6406531045488)

Question 28 : 6406531045488
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.

RULE BASED EXPERT SYSTEMS
A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS

A Rete Net for classification of properties is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3, B4 uniquely identify nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers.
Run the Rete algorithm for the Working Memory shown below, the WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the
Beta nodes point to WMEs residing in Alpha nodes.
For each WME identify its location (node label) in the Rete Net, and prepare the
conflict set for the first cycle, then answer the sub-questions.

[27] Source: 07_BUNDLE 24_paper_2.pdf | Q#23 (ID: 640653907224)

Question 23 : 640653907224
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers.

RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the
Working Memory shown below, the WMEs are in timestamp order. Assume that
WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs
residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the

Working Memory shown below, the WMEs are in timestamp order. Assume that
WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs
residing in Alpha nodes. For each WME identify its location (node label) in the Rete
Net, and prepare the conflict set for the first cycle, then answer the sub-
questions.

<!-- page 393 -->

[28] Source: 07_BUNDLE 24_paper_3.pdf | Q#23 (ID: 640653906785)

Question 23 : 640653906785
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers.

RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the
Working Memory shown below, the WMEs are in timestamp order. Assume that
WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs
residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS A Rete Net for classification of machines is
shown in the figure. The labels A1, A2, A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3
uniquely identify nodes in the network. When required, use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the

Working Memory shown below, the WMEs are in timestamp order. Assume that
WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs
residing in Alpha nodes. For each WME identify its location (node label) in the Rete
Net, and prepare the conflict set for the first cycle, then answer the sub-
questions.

[29] Source: 08_BUNDLE 19_paper_1.pdf | Q#23 (ID: 640653815688)

Question 23 : 640653815688
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the

network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

[30] Source: 08_BUNDLE 19_paper_2.pdf | Q#23 (ID: 640653815295)

Question 23 : 640653815295
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,

<!-- page 394 -->

the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.
RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

[31] Source: 08_BUNDLE 19_paper_3.pdf | Q#23 (ID: 640653821153)

Question 23 : 640653821153
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the

network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

[32] Source: 08_BUNDLE 19_paper_4.pdf | Q#23 (ID: 640653820772)

Question 23 : 640653820772
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of
sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the
network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

RULE BASED EXPERT SYSTEMS A Rete Net for classifying lenses based on
surface properties (convex, concave, planar, radius of curvature, and number of

<!-- page 395 -->

sides) is shown in the figure. Each lens is uniquely identified by “itemNo” attribute,
the remaining classes and attributes are self explanatory. A part of the Rete Net
that classifies mushrooms (as edible or poisonous) is shown in the figure. The
labels A1, A2, ..., A15, ..., B1, B2, …, B5, R1, …, R6 uniquely identify the nodes in the

network. When required, use the above label ordering to break ties and to enter
short answers. Note: beta nodes B4 and B5 compare the radius of curvature of
two surfaces.

[33] Source: 09_BUNDLE 10_paper_1.pdf | Q#23 (ID: 640653701404)

Question 23 : 640653701404
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node
label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

![image q0033 #2](../images/q0033/q0033_p395_02.png)


[34] Source: 09_BUNDLE 10_paper_2.pdf | Q#23 (ID: 640653696530)

<!-- page 396 -->

Question 23 : 640653696530
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node
label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

![image q0034 #2](../images/q0034/q0034_p396_02.png)


[35] Source: 09_BUNDLE 10_paper_3.pdf | Q#23 (ID: 640653696125)

Question 23 : 640653696125
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp

<!-- page 397 -->

order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node
label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

![image q0035 #2](../images/q0035/q0035_p397_02.png)


[36] Source: 09_BUNDLE 10_paper_4.pdf | Q#23 (ID: 640653698878)

Question 23 : 640653698878
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node

<!-- page 398 -->

label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

![image q0036 #2](../images/q0036/q0036_p398_02.png)


[37] Source: 09_BUNDLE 10_paper_5.pdf | Q#23 (ID: 640653698485)

Question 23 : 640653698485
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node
label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

<!-- page 399 -->

![image q0037 #4](../images/q0037/q0037_p399_04.png)


[38] Source: 09_BUNDLE 10_paper_6.pdf | Q#23 (ID: 640653699685)

Question 23 : 640653699685
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms
(as edible or poisonous) is shown in the figure. The labels A1, A2, ..., A10, A16, ..., B1,
B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required, use
the above label ordering to break ties and to enter short answers. Run the Rete
algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes
point to WMEs residing in Alpha nodes. For each WME identify its location (node
label) in the Rete Net, and prepare the conflict set for the first cycle, then answer
the given subquestions.

<!-- page 400 -->

![image q0038 #2](../images/q0038/q0038_p400_02.png)


[39] Source: 09_BUNDLE 10_paper_7.pdf | Q#23 (ID: 640653699272)

Question 23 : 640653699272
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms (as edible or poisonous) is
shown in the figure.
The labels A1, A2, ..., A10, A16, ..., B1, B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required,
use the above label
ordering to break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms (as edible or poisonous) is
shown in the figure.
The labels A1, A2, ..., A10, A16, ..., B1, B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required,
use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the Working Memory shown below, the
WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing
in Alpha
nodes.

RULE BASED EXPERT SYSTEMS A part of the Rete Net that classifies mushrooms (as edible or poisonous) is
shown in the figure.
The labels A1, A2, ..., A10, A16, ..., B1, B2, B3, R1, …, R4 uniquely identify the nodes in the network. When required,
use the above label
ordering to break ties and to enter short answers. Run the Rete algorithm for the Working Memory shown below, the
WMEs are in
timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing
in Alpha
nodes. For each WME identify its location (node label) in the Rete Net, and prepare the conflict set for the first cycle,
then answer
the given subquestions.

<!-- page 401 -->

![image q0039 #5](../images/q0039/q0039_p401_05.png)


[40] Source: 10_BUNDLE 11_paper_1.pdf | Q#22 (ID: 640653614409)

Question 22 : 640653614409
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying
resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely
identify the nodes in the network. When required, use the above label ordering to
break ties and to enter short answers.
RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying
resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely
identify the nodes in the network. When required, use the above label ordering to
break ties and to enter short answers. Run the Rete algorithm for the Working
Memory shown below, the WMEs are in timestamp order. Assume that WMEs
reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing in
Alpha nodes.

RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying
resistors is shown in the figure. The labels A1, A2, ..., A10, A11, ..., B1, ..., B5 uniquely
identify the nodes in the network. When required, use the above label ordering to
break ties and to enter short answers. Run the Rete algorithm for the Working
Memory shown below, the WMEs are in timestamp order. Assume that WMEs
reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing in
Alpha nodes. For each WME identify its location (node label) in the Rete Net, and
prepare the conflict set for the first cycle, then answer the given subquestions.

<!-- page 402 -->

![image q0040 #2](../images/q0040/q0040_p402_02.png)


[41] Source: 10_BUNDLE 11_paper_2.pdf | Q#22 (ID: 640653614039)

Question 22 : 640653614039
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ...,
A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network. When required, use the above label ordering to
break ties and to
enter short answers.
RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ...,
A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network. When required, use the above label ordering to
break ties and to
enter short answers. Run the Rete algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that
WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing in Alpha nodes.
RULE BASED EXPERT SYSTEMS A small part of the Rete Net for classifying resistors is shown in the figure. The
labels A1, A2, ...,
A10, A11, ..., B1, ..., B5 uniquely identify the nodes in the network. When required, use the above label ordering to
break ties and to
enter short answers. Run the Rete algorithm for the Working Memory shown below, the WMEs are in timestamp
order. Assume that

WMEs reside at appropriate Alpha nodes, and the Beta nodes point to WMEs residing in Alpha nodes. For each
WME identify its
location (node label) in the Rete Net, and prepare the conflict set for the first cycle, then answer the given
subquestions.

<!-- page 403 -->

![image q0041 #2](../images/q0041/q0041_p403_02.png)


![image q0041 #3](../images/q0041/q0041_p403_03.png)


[42] Source: 11_BUNDLE 22_paper_1.pdf | Q#22 (ID: 640653565049)

Question 22 : 640653565049
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of machines is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3 uniquely identify nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers.
RULE BASED EXPERT SYSTEMS
A Rete Net for classification of machines is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3 uniquely identify nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers. Run the Rete algorithm for the Working Memory shown below, the WMEs
are in timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and
the Beta nodes point to WMEs residing in Alpha nodes.

<!-- page 404 -->

RULE BASED EXPERT SYSTEMS
A Rete Net for classification of machines is shown in the figure. The labels A1, A2,
A3, ..., A10, A11, A12, A13, ..., and B1, B2, B3 uniquely identify nodes in the network.
When required, use the above label ordering to break ties and to enter short
answers. Run the Rete algorithm for the Working Memory shown below, the WMEs
are in timestamp order. Assume that WMEs reside at appropriate Alpha nodes, and
the Beta nodes point to WMEs residing in Alpha nodes. For each WME identify its
location (node label) in the Rete Net, and prepare the conflict set for the first
cycle, then answer the given subquestions.

![image q0042 #3](../images/q0042/q0042_p404_03.png)


<!-- page 405 -->

15. Rule-Based Expert Systems: Conflict Resolution (78 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#16 (ID: 6406532280138)

Question 16 :
6406532280138
Total Mark : 1.00 | Type : SA
If the Inference Engine uses Specificity as the conflict resolution strategy then
which rule-data tuple(s) will qualify? Enter one rule data tuple as a comma
separated list in the text box: rule name followed by timestamps in ascending
order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: R9,201,202,203,204 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : R3,203,205,206

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#17 (ID: 6406532280139)

Question 17 :
6406532280139
Total Mark : 1.00 | Type : SA

If the Inference Engine uses Recency as the conflict resolution strategy then
which rule-data tuple(s) will qualify? Enter one rule data tuple as a comma
separated list in the text box: rule name followed by timestamps in ascending
order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: R9,201,202,203,204 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : R3,203,205,206

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#16 (ID: 6406532265738)

Question 16 :
6406532265738
Total Mark : 1.00 | Type : SA
If the Inference Engine uses Specificity as the conflict resolution strategy then
which rule-data tuple(s) will qualify? Enter one rule data tuple as a comma
separated list in the text box: rule name followed by timestamps in ascending
order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: R9,201,202,203,204 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : R2,201,202,204

[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#17 (ID: 6406532265739)

Question 17 :
6406532265739
Total Mark : 1.00 | Type : SA

If the Inference Engine uses Recency as the conflict resolution strategy then
which rule-data tuple(s) will qualify? Enter one rule data tuple as a comma
separated list in the text box: rule name followed by timestamps in ascending
order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer
format: R9,201,202,203,204 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer

<!-- page 406 -->

Accepted Answer : R1,203,205,206

[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#23 (ID: 6406532126192)

Question 23 :
6406532126192
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#24 (ID: 6406532126193)

Question 24 :
6406532126193
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[7] Source: 02_BUNDLE 44_paper_2.pdf | Q#23 (ID: 6406532136646)

Question 23 :
6406532136646
Total Mark : 1.00 | Type : MSQ

If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

<!-- page 407 -->

![image q0007 #4](../images/q0007/q0007_p407_04.png)


[8] Source: 02_BUNDLE 44_paper_2.pdf | Q#24 (ID: 6406532136647)

Question 24 :
6406532136647
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

[9] Source: 03_BUNDLE 45_paper_1.pdf | Q#20 (ID: 6406531859417)

Question 20 :
6406531859417
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity for conflict resolution then which rule-
data tuple will fire in the first round?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[10] Source: 03_BUNDLE 45_paper_1.pdf | Q#21 (ID: 6406531859418)

Question 21 :
6406531859418
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency for conflict resolution which rule-data tuple
will fire in the first round?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[11] Source: 04_BUNDLE 32_paper_1.pdf | Q#26 (ID: 6406531433682)

<!-- page 408 -->

Question 26 :
6406531433682
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity for conflict resolution then which rule-
data tuple will fire in the first round?

OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[12] Source: 04_BUNDLE 32_paper_1.pdf | Q#27 (ID: 6406531433683)

Question 27 :
6406531433683
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency for conflict resolution which rule-data tuple
will fire in the first round?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[13] Source: 04_BUNDLE 32_paper_2.pdf | Q#26 (ID: 6406531433255)

Question 26 :
6406531433255
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity for conflict resolution then which rule-
data tuple will fire in the first round?

OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[14] Source: 04_BUNDLE 32_paper_2.pdf | Q#27 (ID: 6406531433256)

Question 27 :
6406531433256
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency for conflict resolution which rule-data tuple
will fire in the first round?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

<!-- page 409 -->

[15] Source: 04_BUNDLE 32_paper_3.pdf | Q#26 (ID: 6406531424249)

Question 26 : 6406531424249
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity for conflict resolution then which rule-data tuple will fire in the first round?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)

(Rocket, 107)

![image q0015 #7](../images/q0015/q0015_p409_07.png)


[16] Source: 04_BUNDLE 32_paper_3.pdf | Q#27 (ID: 6406531424250)

Question 27 : 6406531424250
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency for conflict resolution which rule-data tuple will fire in the first round?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

<!-- page 410 -->

![image q0016 #8](../images/q0016/q0016_p410_08.png)


[17] Source: 04_BUNDLE 32_paper_4.pdf | Q#26 (ID: 6406531423386)

Question 26 :
6406531423386
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity for conflict resolution then which rule-
data tuple will fire in the first round?

OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[18] Source: 04_BUNDLE 32_paper_4.pdf | Q#27 (ID: 6406531423387)

Question 27 :
6406531423387
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency for conflict resolution which rule-data tuple
will fire in the first round?
OPTIONS :
(Liquid-Fuel-Rocket, 102, 107)
(Solid-Fuel-Rocket, 107, 101)
(Windmill, 105, 104)
(Generator, 104)
(Generator, 106)
(Rocket, 107)

[19] Source: 05_BUNDLE 27_paper_1.pdf | Q#25 (ID: 6406531250070)

Question 25 :
6406531250070
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.

<!-- page 411 -->

OPTIONS :

[20] Source: 05_BUNDLE 27_paper_1.pdf | Q#26 (ID: 6406531250071)

Question 26 :
6406531250071
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.

OPTIONS :

[21] Source: 05_BUNDLE 27_paper_2.pdf | Q#25 (ID: 6406531249596)

Question 25 : 6406531249596
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then identify the rule-data tuple that will be
ready to
fire.
OPTIONS :

[22] Source: 05_BUNDLE 27_paper_2.pdf | Q#26 (ID: 6406531249597)

Question 26 : 6406531249597
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then identify the rule-data tuples that will be
ready to fire.
If multiple rule-data tuples qualify then choose one.
OPTIONS :

[23] Source: 05_BUNDLE 27_paper_3.pdf | Q#25 (ID: 6406531250746)

Question 25 :
6406531250746
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.

OPTIONS :

[24] Source: 05_BUNDLE 27_paper_3.pdf | Q#26 (ID: 6406531250747)

Question 26 :
6406531250747
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :

[25] Source: 05_BUNDLE 27_paper_4.pdf | Q#25 (ID: 6406531250351)

Question 25 :
6406531250351
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.

OPTIONS :

<!-- page 412 -->

[26] Source: 05_BUNDLE 27_paper_4.pdf | Q#26 (ID: 6406531250352)

Question 26 :
6406531250352
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :

[27] Source: 05_BUNDLE 27_paper_5.pdf | Q#25 (ID: 6406531245882)

Question 25 :
6406531245882
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :

[28] Source: 05_BUNDLE 27_paper_5.pdf | Q#26 (ID: 6406531245883)

Question 26 :
6406531245883
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.

OPTIONS :

[29] Source: 05_BUNDLE 27_paper_6.pdf | Q#25 (ID: 6406531245476)

Question 25 :
6406531245476
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :

[30] Source: 05_BUNDLE 27_paper_6.pdf | Q#26 (ID: 6406531245477)

Question 26 :
6406531245477
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.

OPTIONS :

[31] Source: 05_BUNDLE 27_paper_7.pdf | Q#25 (ID: 6406531251614)

Question 25 :
6406531251614
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :

[32] Source: 05_BUNDLE 27_paper_7.pdf | Q#26 (ID: 6406531251615)

<!-- page 413 -->

Question 26 :
6406531251615
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :

[33] Source: 05_BUNDLE 27_paper_8.pdf | Q#25 (ID: 6406531251157)

Question 25 :
6406531251157
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :

[34] Source: 05_BUNDLE 27_paper_8.pdf | Q#26 (ID: 6406531251158)

Question 26 :
6406531251158
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :

[35] Source: 06_BUNDLE 21_paper_1.pdf | Q#30 (ID: 6406531041220)

Question 30 :
6406531041220
Total Mark : 1.00 | Type : MCQ

If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[36] Source: 06_BUNDLE 21_paper_1.pdf | Q#31 (ID: 6406531041221)

Question 31 :
6406531041221
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :

[37] Source: 06_BUNDLE 21_paper_2.pdf | Q#30 (ID: 6406531040796)

Question 30 :
6406531040796
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[38] Source: 06_BUNDLE 21_paper_2.pdf | Q#31 (ID: 6406531040797)

Question 31 :
6406531040797
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then

<!-- page 414 -->

which of the following rule-data tuples will qualify?.
OPTIONS :

[39] Source: 06_BUNDLE 21_paper_3.pdf | Q#30 (ID: 6406531045920)

Question 30 :
6406531045920
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[40] Source: 06_BUNDLE 21_paper_3.pdf | Q#31 (ID: 6406531045921)

Question 31 :
6406531045921
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[41] Source: 06_BUNDLE 21_paper_4.pdf | Q#30 (ID: 6406531045490)

Question 30 :
6406531045490
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[42] Source: 06_BUNDLE 21_paper_4.pdf | Q#31 (ID: 6406531045491)

Question 31 :
6406531045491
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

[43] Source: 07_BUNDLE 24_paper_1.pdf | Q#25 (ID: 640653904126)

Question 25 :
640653904126
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[44] Source: 07_BUNDLE 24_paper_1.pdf | Q#26 (ID: 640653904127)

Question 26 :
640653904127
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

<!-- page 415 -->

Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[45] Source: 07_BUNDLE 24_paper_2.pdf | Q#25 (ID: 640653907226)

Question 25 :
640653907226
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105

Truck,101,103,106

[46] Source: 07_BUNDLE 24_paper_2.pdf | Q#26 (ID: 640653907227)

Question 26 :
640653907227
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

[47] Source: 07_BUNDLE 24_paper_3.pdf | Q#25 (ID: 640653906787)

Question 25 :
640653906787
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105

Truck,101,103,106

[48] Source: 07_BUNDLE 24_paper_3.pdf | Q#26 (ID: 640653906788)

Question 26 :
640653906788
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

<!-- page 416 -->

[49] Source: 07_BUNDLE 24_paper_4.pdf | Q#25 (ID: 640653907784)

Question 25 :
640653907784
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[50] Source: 07_BUNDLE 24_paper_4.pdf | Q#26 (ID: 640653907785)

Question 26 :
640653907785
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[51] Source: 08_BUNDLE 19_paper_1.pdf | Q#25 (ID: 640653815690)

Question 25 :
640653815690
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,105
R3,101,104
R4,102,103
R5,102

[52] Source: 08_BUNDLE 19_paper_1.pdf | Q#26 (ID: 640653815691)

Question 26 :
640653815691
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R2,103,107
R3,101,104
R4,102,103
R6,107

[53] Source: 08_BUNDLE 19_paper_2.pdf | Q#25 (ID: 640653815297)

Question 25 :
640653815297
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :

<!-- page 417 -->

R1,105
R3,101,104
R4,102,103
R5,102

[54] Source: 08_BUNDLE 19_paper_2.pdf | Q#26 (ID: 640653815298)

Question 26 :
640653815298
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R2,103,107
R3,101,104
R4,102,103
R6,107

[55] Source: 08_BUNDLE 19_paper_3.pdf | Q#25 (ID: 640653821155)

Question 25 :
640653821155
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,105
R3,101,104
R4,102,103
R5,102

[56] Source: 08_BUNDLE 19_paper_3.pdf | Q#26 (ID: 640653821156)

Question 26 :
640653821156
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R2,103,107
R3,101,104
R4,102,103
R6,107

[57] Source: 08_BUNDLE 19_paper_4.pdf | Q#25 (ID: 640653820774)

Question 25 :
640653820774
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,105
R3,101,104
R4,102,103
R5,102

[58] Source: 08_BUNDLE 19_paper_4.pdf | Q#26 (ID: 640653820775)

<!-- page 418 -->

Question 26 :
640653820775
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R2,103,107
R3,101,104
R4,102,103
R6,107

[59] Source: 09_BUNDLE 10_paper_1.pdf | Q#25 (ID: 640653701406)

Question 25 :
640653701406
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[60] Source: 09_BUNDLE 10_paper_1.pdf | Q#26 (ID: 640653701407)

Question 26 :
640653701407
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103

R3,104,106

[61] Source: 09_BUNDLE 10_paper_2.pdf | Q#25 (ID: 640653696532)

Question 25 :
640653696532
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[62] Source: 09_BUNDLE 10_paper_2.pdf | Q#26 (ID: 640653696533)

<!-- page 419 -->

Question 26 :
640653696533
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103

R3,104,106

[63] Source: 09_BUNDLE 10_paper_3.pdf | Q#25 (ID: 640653696127)

Question 25 :
640653696127
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[64] Source: 09_BUNDLE 10_paper_3.pdf | Q#26 (ID: 640653696128)

Question 26 :
640653696128
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103

R3,104,106

[65] Source: 09_BUNDLE 10_paper_4.pdf | Q#25 (ID: 640653698880)

Question 25 :
640653698880
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

<!-- page 420 -->

[66] Source: 09_BUNDLE 10_paper_4.pdf | Q#26 (ID: 640653698881)

Question 26 :
640653698881
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103

R3,104,106

[67] Source: 09_BUNDLE 10_paper_5.pdf | Q#25 (ID: 640653698487)

Question 25 :
640653698487
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[68] Source: 09_BUNDLE 10_paper_5.pdf | Q#26 (ID: 640653698488)

Question 26 :
640653698488
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?.
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103

R3,104,106

[69] Source: 09_BUNDLE 10_paper_6.pdf | Q#25 (ID: 640653699687)

Question 25 :
640653699687
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208

<!-- page 421 -->

R1,203,206
R4,205,208

[70] Source: 09_BUNDLE 10_paper_6.pdf | Q#26 (ID: 640653699688)

Question 26 :
640653699688
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
which of the following rule-data tuples will qualify?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206

R4,205,208

[71] Source: 09_BUNDLE 10_paper_7.pdf | Q#25 (ID: 640653699274)

Question 25 : 640653699274
Total Mark : 1.00 | Type : MSQ
If the Inference Engine uses Specificity as the conflict resolution strategy then which of the following rule-data tuples
will qualify?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

![image q0071 #2](../images/q0071/q0071_p421_02.png)


[72] Source: 09_BUNDLE 10_paper_7.pdf | Q#26 (ID: 640653699275)

Question 26 : 640653699275
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then which of the following rule-data tuples
will qualify?
OPTIONS :
R1,205,206
R2,209

<!-- page 422 -->

R3,204,207
R4,203,208
R1,203,206
R4,205,208

![image q0072 #4](../images/q0072/q0072_p422_04.png)


[73] Source: 10_BUNDLE 11_paper_1.pdf | Q#24 (ID: 640653614411)

Question 24 :
640653614411
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

[74] Source: 10_BUNDLE 11_paper_1.pdf | Q#25 (ID: 640653614412)

Question 25 :
640653614412
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

[75] Source: 10_BUNDLE 11_paper_2.pdf | Q#24 (ID: 640653614041)

Question 24 : 640653614041
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then identify the rule-data tuple that will be
ready to

<!-- page 423 -->

fire.
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

[76] Source: 10_BUNDLE 11_paper_2.pdf | Q#25 (ID: 640653614042)

Question 25 : 640653614042
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then identify the rule-data tuples that will be
ready to fire.
If multiple rule-data tuples qualify then choose one.
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

[77] Source: 11_BUNDLE 22_paper_1.pdf | Q#24 (ID: 640653565051)

Question 24 :
640653565051
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Specificity as the conflict resolution strategy then
identify the rule-data tuple that will be ready to fire.
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

[78] Source: 11_BUNDLE 22_paper_1.pdf | Q#25 (ID: 640653565052)

Question 25 :
640653565052
Total Mark : 1.00 | Type : MCQ
If the Inference Engine uses Recency as the conflict resolution strategy then
identify the rule-data tuples that will be ready to fire. If multiple rule-data tuples
qualify then choose one.
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

<!-- page 424 -->

General / Other Search Concepts (175 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#2 (ID: 6406532280124)

Question 2 : 6406532280124
Total Mark : 0.00 | Type : COMPREHENSION
Answer the given sub-questions based on the above problem using algorithms
presented in the lectures.

![image q0001 #5](../images/q0001/q0001_p424_05.png)


![image q0001 #6](../images/q0001/q0001_p424_06.png)


[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#9 (ID: 6406532280131)

Question 9 : 6406532280131
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : B,D,E

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#15 (ID: 6406532280137)

Question 15 :
6406532280137
Total Mark : 1.00 | Type : SA
Identify the rule-data tuples in the conflict-set. Enter one rule data tuple from the
conflict-set as a comma separated list in the text box: rule name followed by
timestamps in ascending order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: R9,201,202,203,204 Answers Case Sensitive : No

<!-- page 425 -->

Answer (Alphanumeric):
Answer
Accepted Answer : R3,203,205,206

[4] Source: 01_BUNDLE 54_paper_1.pdf | Q#23 (ID: 6406532280145)

Question 23 :
6406532280145
Total Mark : 1.00 | Type : SA
Find the new propositions that will be added to layer k+1? Enter one of the new
propositions in the text box. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : on(A,D)

[5] Source: 01_BUNDLE 54_paper_2.pdf | Q#9 (ID: 6406532265731)

Question 9 : 6406532265731
Total Mark : 1.00 | Type : SA
Let the AlphaBeta algorithm process the subtree with alpha=60 and beta=80,
identify the leaf node(s) explored by the algorithm, and enter those nodes in the
text box.
Enter a comma separated list of node labels. NO SPACES, TABS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answers Case Sensitive : No

Answer (Alphanumeric):
Answer
Accepted Answer : A,C,F

![image q0005 #3](../images/q0005/q0005_p425_03.png)


[6] Source: 01_BUNDLE 54_paper_2.pdf | Q#15 (ID: 6406532265737)

Question 15 :
6406532265737
Total Mark : 1.00 | Type : SA
Identify the rule-data tuples in the conflict-set. Enter one rule data tuple from the
conflict-set as a comma separated list in the text box: rule name followed by
timestamps in ascending order. NO SPACES, TABS, BRACKETS OR EXTRANEOUS
CHARACTERS. Answer format: R9,201,202,203,204 Answers Case Sensitive : No

<!-- page 426 -->

Answer (Alphanumeric):
Answer
Accepted Answer : R1,203,205,206

[7] Source: 01_BUNDLE 54_paper_2.pdf | Q#23 (ID: 6406532265745)

Question 23 :
6406532265745
Total Mark : 1.00 | Type : SA
Find the new propositions that will be added to layer k+1? Enter one of the new
propositions in the text box. Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : on(A,D)

[8] Source: 02_BUNDLE 44_paper_1.pdf | Q#5 (ID: 6406532126174)

Question 5 : 6406532126174
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH ALGORITHMS Answer the given subquestions.

[9] Source: 02_BUNDLE 44_paper_1.pdf | Q#10 (ID: 6406532126179)

Question 10 :
6406532126179
Total Mark : 1.00 | Type : SA
Enter the optimal eval assignment (evals of nodes A to D) in the text box. Enter a
comma separated list of evals. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: 1,2,3,4 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 3,1,4,2

![image q0009 #5](../images/q0009/q0009_p426_05.png)


[10] Source: 02_BUNDLE 44_paper_1.pdf | Q#22 (ID: 6406532126191)

Question 22 :
6406532126191
Total Mark : 1.00 | Type : MSQ

<!-- page 427 -->

Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

[11] Source: 02_BUNDLE 44_paper_1.pdf | Q#25 (ID: 6406532126194)

Question 25 : 6406532126194
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING 1 Answer the given subquestions.

[12] Source: 02_BUNDLE 44_paper_1.pdf | Q#26 (ID: 6406532126195)

Question 26 :
6406532126195
Total Mark : 1.00 | Type : MSQ

Consider actions a and b and the two orderings (a then b) and (b then a). Which of
the following conditions (each taken independently) will make both of the
orderings feasible?
OPTIONS :
P is in pre(a) and also in pre(b).
P is in del-effects(a) and also in del-effects(b).
None of these.

[13] Source: 02_BUNDLE 44_paper_1.pdf | Q#35 (ID: 6406532126204)

Question 35 :
6406532126204
Total Mark : 1.00 | Type : MCQ
For the given planning problem, does a plan exist?
OPTIONS :
Yes
No
Cannot be determined

[14] Source: 02_BUNDLE 44_paper_1.pdf | Q#38 (ID: 6406532126207)

Question 38 :
6406532126207
Total Mark : 1.00 | Type : MSQ
Which of the following tuples occur in R_AC?
OPTIONS :
(1,2)
(2,1)
(2,4)

(4,2)

<!-- page 428 -->

![image q0014 #6](../images/q0014/q0014_p428_06.png)


[15] Source: 02_BUNDLE 44_paper_1.pdf | Q#39 (ID: 6406532126208)

Question 39 :
6406532126208
Total Mark : 1.00 | Type : MSQ
Which of the following tuples occur in R_BA?
OPTIONS :
(1,4)
(2,1)
(3,1)
(4,2)

[16] Source: 02_BUNDLE 44_paper_2.pdf | Q#5 (ID: 6406532136628)

Question 5 : 6406532136628
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH ALGORITHMS Answer the given subquestions.

[17] Source: 02_BUNDLE 44_paper_2.pdf | Q#10 (ID: 6406532136633)

Question 10 :
6406532136633
Total Mark : 1.00 | Type : SA
Enter the optimal eval assignment (evals of nodes A to D) in the text box. Enter a
comma separated list of evals. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS CHARACTERS. Answer format: 1,2,3,4 Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 1,3,2,4

<!-- page 429 -->

![image q0017 #4](../images/q0017/q0017_p429_04.png)


[18] Source: 02_BUNDLE 44_paper_2.pdf | Q#22 (ID: 6406532136645)

Question 22 :
6406532136645
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

![image q0018 #7](../images/q0018/q0018_p429_07.png)


[19] Source: 02_BUNDLE 44_paper_2.pdf | Q#25 (ID: 6406532136648)

Question 25 : 6406532136648
Total Mark : 0.00 | Type : COMPREHENSION

AUTOMATED PLANNING 1 Answer the given subquestions.

[20] Source: 02_BUNDLE 44_paper_2.pdf | Q#26 (ID: 6406532136649)

<!-- page 430 -->

Question 26 :
6406532136649
Total Mark : 1.00 | Type : MSQ
Consider actions a and b and two feasible orderings (a then b) and (b then a).
Which of the following conditions (each taken independently) will produce
different outcomes for each ordering?
OPTIONS :
P is in pre(a) and Q is in del-effects(b).
P is in add-effects(a) and also in del-effects(b).
None of these.

[21] Source: 02_BUNDLE 44_paper_2.pdf | Q#35 (ID: 6406532136658)

Question 35 :
6406532136658
Total Mark : 1.00 | Type : MCQ
For the given planning problem, does a plan exist?
OPTIONS :
Yes
No
Cannot be determined

[22] Source: 02_BUNDLE 44_paper_2.pdf | Q#38 (ID: 6406532136661)

Question 38 :
6406532136661
Total Mark : 1.00 | Type : MSQ
Which of the following tuples occur in R_AC?
OPTIONS :
(1,2)
(2,1)
(2,4)

(4,2)

![image q0022 #2](../images/q0022/q0022_p430_02.png)


[23] Source: 02_BUNDLE 44_paper_2.pdf | Q#39 (ID: 6406532136662)

Question 39 :
6406532136662
Total Mark : 1.00 | Type : MSQ
Which of the following tuples occur in R_BA?
OPTIONS :
(1,3)
(2,2)
(3,1)
(4,2)

[24] Source: 03_BUNDLE 45_paper_1.pdf | Q#4 (ID: 6406531859401)

<!-- page 431 -->

Question 4 :
6406531859401
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : S,A,D,G

![image q0024 #3](../images/q0024/q0024_p431_03.png)


[25] Source: 03_BUNDLE 45_paper_1.pdf | Q#12 (ID: 6406531859409)

Question 12 :
6406531859409
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,C,D

![image q0025 #3](../images/q0025/q0025_p431_03.png)


[26] Source: 03_BUNDLE 45_paper_1.pdf | Q#13 (ID: 6406531859410)

Question 13 :
6406531859410
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No

Answer (Alphanumeric):

<!-- page 432 -->

Answer
Accepted Answer : A,C,D

![image q0026 #2](../images/q0026/q0026_p432_02.png)


[27] Source: 03_BUNDLE 45_paper_1.pdf | Q#15 (ID: 6406531859412)

Question 15 :
6406531859412
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : S,C,B,G

![image q0027 #5](../images/q0027/q0027_p432_05.png)


<!-- page 433 -->

![image q0027 #6](../images/q0027/q0027_p433_06.png)


[28] Source: 03_BUNDLE 45_paper_1.pdf | Q#16 (ID: 6406531859413)

Question 16 :
6406531859413
Total Mark : 1.00 | Type : SA
Answers Case Sensitive : No
Answer (Alphanumeric):
Answer
Accepted Answer : 22,24,26,28

![image q0028 #7](../images/q0028/q0028_p433_07.png)


[29] Source: 03_BUNDLE 45_paper_1.pdf | Q#22 (ID: 6406531859419)

Question 22 : 6406531859419
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING 1 Answer the given subquestions.

[30] Source: 03_BUNDLE 45_paper_1.pdf | Q#23 (ID: 6406531859420)

Question 23 :
6406531859420
Total Mark : 1.00 | Type : MCQ
Consider actions a and b and two feasible orderings (a then b) and (b then a).
Which of the following conditions will produce different outcomes for each
ordering?
OPTIONS :
P is in pre(a) and also in del-effects(b).

P is in add-effects(a) and also in del-effects(b).
None of these.

<!-- page 434 -->

[31] Source: 03_BUNDLE 45_paper_1.pdf | Q#27 (ID: 6406531859424)

Question 27 :
6406531859424
Total Mark : 1.00 | Type : MCQ
What can you conclude about layer k?
OPTIONS :
Layer k describes the start state of the planning problem.
Layer k cannot describe the start state of the planning problem.
There is insufficient information to comment on layer k.

![image q0031 #4](../images/q0031/q0031_p434_04.png)


[32] Source: 04_BUNDLE 32_paper_1.pdf | Q#1 (ID: 6406531433657)

Question 1 : 6406531433657
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 435 -->

![image q0032 #4](../images/q0032/q0032_p435_04.png)


[33] Source: 04_BUNDLE 32_paper_1.pdf | Q#16 (ID: 6406531433672)

Question 16 :
6406531433672
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
I,K
E,F,G
E,F
I,J,K

![image q0033 #3](../images/q0033/q0033_p435_03.png)


[34] Source: 04_BUNDLE 32_paper_1.pdf | Q#17 (ID: 6406531433673)

Question 17 :
6406531433673
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer

<!-- page 436 -->

Accepted Answer : A,C,D

[35] Source: 04_BUNDLE 32_paper_1.pdf | Q#19 (ID: 6406531433675)

Question 19 :
6406531433675
Total Mark : 1.00 | Type : SA
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

![image q0035 #3](../images/q0035/q0035_p436_03.png)


[36] Source: 04_BUNDLE 32_paper_1.pdf | Q#21 (ID: 6406531433677)

Question 21 :
6406531433677
Total Mark : 1.00 | Type : SA

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A

![image q0036 #3](../images/q0036/q0036_p436_03.png)


[37] Source: 04_BUNDLE 32_paper_1.pdf | Q#23 (ID: 6406531433679)

<!-- page 437 -->

Question 23 :
6406531433679
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 56

![image q0037 #5](../images/q0037/q0037_p437_05.png)


[38] Source: 04_BUNDLE 32_paper_2.pdf | Q#1 (ID: 6406531433230)

Question 1 : 6406531433230
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0038 #3](../images/q0038/q0038_p437_03.png)


[39] Source: 04_BUNDLE 32_paper_2.pdf | Q#16 (ID: 6406531433245)

Question 16 :
6406531433245

<!-- page 438 -->

Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
I,K
E,F,G
E,F
I,J,K

![image q0039 #6](../images/q0039/q0039_p438_06.png)


[40] Source: 04_BUNDLE 32_paper_2.pdf | Q#17 (ID: 6406531433246)

Question 17 :
6406531433246
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D

[41] Source: 04_BUNDLE 32_paper_2.pdf | Q#19 (ID: 6406531433248)

Question 19 :
6406531433248
Total Mark : 1.00 | Type : SA
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

<!-- page 439 -->

![image q0041 #4](../images/q0041/q0041_p439_04.png)


[42] Source: 04_BUNDLE 32_paper_2.pdf | Q#21 (ID: 6406531433250)

Question 21 :
6406531433250
Total Mark : 1.00 | Type : SA

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A

![image q0042 #4](../images/q0042/q0042_p439_04.png)


[43] Source: 04_BUNDLE 32_paper_2.pdf | Q#23 (ID: 6406531433252)

Question 23 :
6406531433252
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 56

<!-- page 440 -->

![image q0043 #5](../images/q0043/q0043_p440_05.png)


[44] Source: 04_BUNDLE 32_paper_3.pdf | Q#1 (ID: 6406531424224)

Question 1 : 6406531424224
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH METHODS FOR PROBLEM
SOLVING (COMPUTER
BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO
CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE
SECTION AT THE TOP FOR
THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[45] Source: 04_BUNDLE 32_paper_3.pdf | Q#16 (ID: 6406531424239)

Question 16 : 6406531424239
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
I,K
E,F,G
E,F
I,J,K

<!-- page 441 -->

![image q0045 #2](../images/q0045/q0045_p441_02.png)


[46] Source: 04_BUNDLE 32_paper_3.pdf | Q#17 (ID: 6406531424240)

Question 17 : 6406531424240
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES, TABS, DOTS, BRACKETS OR
EXTRANEOUS
CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D

![image q0046 #2](../images/q0046/q0046_p441_02.png)


[47] Source: 04_BUNDLE 32_paper_3.pdf | Q#19 (ID: 6406531424242)

Question 19 : 6406531424242
Total Mark : 1.00 | Type : SA
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

<!-- page 442 -->

![image q0047 #4](../images/q0047/q0047_p442_04.png)


[48] Source: 04_BUNDLE 32_paper_3.pdf | Q#21 (ID: 6406531424244)

Question 21 : 6406531424244
Total Mark : 1.00 | Type : SA
Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A

![image q0048 #3](../images/q0048/q0048_p442_03.png)


<!-- page 443 -->

![image q0048 #4](../images/q0048/q0048_p443_04.png)


[49] Source: 04_BUNDLE 32_paper_3.pdf | Q#23 (ID: 6406531424246)

Question 23 : 6406531424246
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 56

![image q0049 #2](../images/q0049/q0049_p443_02.png)


![image q0049 #3](../images/q0049/q0049_p443_03.png)


<!-- page 444 -->

[50] Source: 04_BUNDLE 32_paper_4.pdf | Q#1 (ID: 6406531423361)

Question 1 : 6406531423361
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0050 #2](../images/q0050/q0050_p444_02.png)


[51] Source: 04_BUNDLE 32_paper_4.pdf | Q#16 (ID: 6406531423376)

Question 16 :
6406531423376
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
I,K
E,F,G
E,F
I,J,K

<!-- page 445 -->

![image q0051 #4](../images/q0051/q0051_p445_04.png)


[52] Source: 04_BUNDLE 32_paper_4.pdf | Q#17 (ID: 6406531423377)

Question 17 :
6406531423377
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,C,D

[53] Source: 04_BUNDLE 32_paper_4.pdf | Q#19 (ID: 6406531423379)

Question 19 :
6406531423379
Total Mark : 1.00 | Type : SA
Answer (Alphanumeric):
Answer
Accepted Answer : A,B,E,I

![image q0053 #1](../images/q0053/q0053_p445_01.png)


[54] Source: 04_BUNDLE 32_paper_4.pdf | Q#21 (ID: 6406531423381)

<!-- page 446 -->

Question 21 :
6406531423381
Total Mark : 1.00 | Type : SA

Answer (Alphanumeric):
Answer
Accepted Answer : S,B,A

![image q0054 #2](../images/q0054/q0054_p446_02.png)


[55] Source: 04_BUNDLE 32_paper_4.pdf | Q#23 (ID: 6406531423383)

Question 23 :
6406531423383
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 56

![image q0055 #3](../images/q0055/q0055_p446_03.png)


[56] Source: 05_BUNDLE 27_paper_1.pdf | Q#1 (ID: 6406531250046)

<!-- page 447 -->

Question 1 : 6406531250046
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0056 #2](../images/q0056/q0056_p447_02.png)


[57] Source: 05_BUNDLE 27_paper_1.pdf | Q#15 (ID: 6406531250060)

Question 15 :
6406531250060
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,F

A,B,D,F
A,D,E
B,D,F

<!-- page 448 -->

![image q0057 #4](../images/q0057/q0057_p448_04.png)


[58] Source: 05_BUNDLE 27_paper_1.pdf | Q#24 (ID: 6406531250069)

Question 24 :
6406531250069
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?

OPTIONS :

![image q0058 #4](../images/q0058/q0058_p448_04.png)


[59] Source: 05_BUNDLE 27_paper_2.pdf | Q#1 (ID: 6406531249572)

Question 1 : 6406531249572
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH METHODS FOR PROBLEM
SOLVING (COMPUTER
BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO
CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE

<!-- page 449 -->

SECTION AT THE TOP FOR
THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[60] Source: 05_BUNDLE 27_paper_2.pdf | Q#15 (ID: 6406531249586)

Question 15 : 6406531249586
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,F
A,B,D,F
A,D,E
B,D,F

![image q0060 #4](../images/q0060/q0060_p449_04.png)


[61] Source: 05_BUNDLE 27_paper_2.pdf | Q#24 (ID: 6406531249595)

Question 24 : 6406531249595
Total Mark : 1.00 | Type : MSQ

Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

<!-- page 450 -->

![image q0061 #3](../images/q0061/q0061_p450_03.png)


![image q0061 #4](../images/q0061/q0061_p450_04.png)


[62] Source: 05_BUNDLE 27_paper_3.pdf | Q#1 (ID: 6406531250722)

Question 1 : 6406531250722
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 451 -->

![image q0062 #2](../images/q0062/q0062_p451_02.png)


[63] Source: 05_BUNDLE 27_paper_3.pdf | Q#15 (ID: 6406531250736)

Question 15 :
6406531250736
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
C,D,E
A,C
A,B
A,D,F

![image q0063 #4](../images/q0063/q0063_p451_04.png)


[64] Source: 05_BUNDLE 27_paper_3.pdf | Q#24 (ID: 6406531250745)

Question 24 :
6406531250745
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

<!-- page 452 -->

[65] Source: 05_BUNDLE 27_paper_4.pdf | Q#1 (ID: 6406531250327)

Question 1 : 6406531250327
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0065 #1](../images/q0065/q0065_p452_01.png)


[66] Source: 05_BUNDLE 27_paper_4.pdf | Q#15 (ID: 6406531250341)

Question 15 :
6406531250341
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
C,D,E
A,C
A,B
A,D,F

<!-- page 453 -->

![image q0066 #2](../images/q0066/q0066_p453_02.png)


[67] Source: 05_BUNDLE 27_paper_4.pdf | Q#24 (ID: 6406531250350)

Question 24 :
6406531250350
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[68] Source: 05_BUNDLE 27_paper_5.pdf | Q#1 (ID: 6406531245858)

Question 1 : 6406531245858
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 454 -->

![image q0068 #2](../images/q0068/q0068_p454_02.png)


[69] Source: 05_BUNDLE 27_paper_5.pdf | Q#15 (ID: 6406531245872)

Question 15 :
6406531245872
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,F

A,B,D,F
A,D,E
B,D,F

![image q0069 #3](../images/q0069/q0069_p454_03.png)


[70] Source: 05_BUNDLE 27_paper_5.pdf | Q#24 (ID: 6406531245881)

Question 24 :
6406531245881
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?

<!-- page 455 -->

OPTIONS :

![image q0070 #4](../images/q0070/q0070_p455_04.png)


[71] Source: 05_BUNDLE 27_paper_6.pdf | Q#1 (ID: 6406531245452)

Question 1 : 6406531245452
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0071 #3](../images/q0071/q0071_p455_03.png)


[72] Source: 05_BUNDLE 27_paper_6.pdf | Q#15 (ID: 6406531245466)

<!-- page 456 -->

Question 15 :
6406531245466
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,F

A,B,D,F
A,D,E
B,D,F

![image q0072 #5](../images/q0072/q0072_p456_05.png)


[73] Source: 05_BUNDLE 27_paper_6.pdf | Q#24 (ID: 6406531245475)

Question 24 :
6406531245475
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?

OPTIONS :

<!-- page 457 -->

![image q0073 #3](../images/q0073/q0073_p457_03.png)


[74] Source: 05_BUNDLE 27_paper_7.pdf | Q#1 (ID: 6406531251590)

Question 1 : 6406531251590
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0074 #2](../images/q0074/q0074_p457_02.png)


[75] Source: 05_BUNDLE 27_paper_7.pdf | Q#15 (ID: 6406531251604)

Question 15 :
6406531251604
Total Mark : 1.00 | Type : MSQ

<!-- page 458 -->

Which of the following is a strategy for the MAX player?
OPTIONS :
C,D,E
A,C
A,B
A,D,F

[76] Source: 05_BUNDLE 27_paper_7.pdf | Q#24 (ID: 6406531251613)

Question 24 :
6406531251613
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[77] Source: 05_BUNDLE 27_paper_8.pdf | Q#1 (ID: 6406531251133)

Question 1 : 6406531251133
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0077 #6](../images/q0077/q0077_p458_06.png)


[78] Source: 05_BUNDLE 27_paper_8.pdf | Q#15 (ID: 6406531251147)

Question 15 :
6406531251147
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
C,D,E
A,C
A,B

<!-- page 459 -->

A,D,F

![image q0078 #3](../images/q0078/q0078_p459_03.png)


[79] Source: 05_BUNDLE 27_paper_8.pdf | Q#24 (ID: 6406531251156)

Question 24 :
6406531251156
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[80] Source: 06_BUNDLE 21_paper_1.pdf | Q#1 (ID: 6406531041196)

Question 1 : 6406531041196
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 460 -->

![image q0080 #4](../images/q0080/q0080_p460_04.png)


[81] Source: 06_BUNDLE 21_paper_1.pdf | Q#15 (ID: 6406531041210)

Question 15 :
6406531041210
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C,F
C,D,E,G,H
F,G,H

G,H

[82] Source: 06_BUNDLE 21_paper_1.pdf | Q#16 (ID: 6406531041211)

Question 16 :
6406531041211
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX, and enter the label(s) of those
leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B

[83] Source: 06_BUNDLE 21_paper_1.pdf | Q#17 (ID: 6406531041212)

Question 17 :
6406531041212
Total Mark : 1.00 | Type : SA
Identify all the leaf nodes that do not affect the value of the game when played
perfectly, and enter the label(s) of those leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E,G,H

[84] Source: 06_BUNDLE 21_paper_1.pdf | Q#29 (ID: 6406531041219)

Question 29 :
6406531041219
Total Mark : 1.00 | Type : MSQ

<!-- page 461 -->

Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[85] Source: 06_BUNDLE 21_paper_2.pdf | Q#1 (ID: 6406531040772)

Question 1 : 6406531040772
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0085 #5](../images/q0085/q0085_p461_05.png)


[86] Source: 06_BUNDLE 21_paper_2.pdf | Q#15 (ID: 6406531040786)

Question 15 :
6406531040786
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C,F
C,D,E,G,H
F,G,H
G,H

<!-- page 462 -->

![image q0086 #2](../images/q0086/q0086_p462_02.png)


[87] Source: 06_BUNDLE 21_paper_2.pdf | Q#16 (ID: 6406531040787)

Question 16 :
6406531040787
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX, and enter the label(s) of those
leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : A,B

[88] Source: 06_BUNDLE 21_paper_2.pdf | Q#17 (ID: 6406531040788)

Question 17 :
6406531040788
Total Mark : 1.00 | Type : SA
Identify all the leaf nodes that do not affect the value of the game when played
perfectly, and enter the label(s) of those leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E,G,H

[89] Source: 06_BUNDLE 21_paper_2.pdf | Q#29 (ID: 6406531040795)

Question 29 :
6406531040795
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[90] Source: 06_BUNDLE 21_paper_3.pdf | Q#1 (ID: 6406531045896)

Question 1 : 6406531045896
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH

<!-- page 463 -->

METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0090 #1](../images/q0090/q0090_p463_01.png)


[91] Source: 06_BUNDLE 21_paper_3.pdf | Q#15 (ID: 6406531045910)

Question 15 :
6406531045910
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C,F
A,D
C,D,E
F,G,H

![image q0091 #3](../images/q0091/q0091_p463_03.png)


<!-- page 464 -->

[92] Source: 06_BUNDLE 21_paper_3.pdf | Q#16 (ID: 6406531045911)

Question 16 :
6406531045911
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX, and enter the label(s) of those
leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : B,E

[93] Source: 06_BUNDLE 21_paper_3.pdf | Q#17 (ID: 6406531045912)

Question 17 :
6406531045912
Total Mark : 1.00 | Type : SA
Identify all the leaf nodes that do not affect the value of the game when played
perfectly, and enter the label(s) of those leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E,G,H

[94] Source: 06_BUNDLE 21_paper_3.pdf | Q#29 (ID: 6406531045919)

Question 29 :
6406531045919
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[95] Source: 06_BUNDLE 21_paper_4.pdf | Q#1 (ID: 6406531045466)

Question 1 : 6406531045466
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU
SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 465 -->

![image q0095 #2](../images/q0095/q0095_p465_02.png)


[96] Source: 06_BUNDLE 21_paper_4.pdf | Q#15 (ID: 6406531045480)

Question 15 :
6406531045480
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C,F
A,D
C,D,E
F,G,H

![image q0096 #2](../images/q0096/q0096_p465_02.png)


[97] Source: 06_BUNDLE 21_paper_4.pdf | Q#16 (ID: 6406531045481)

Question 16 :
6406531045481
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX, and enter the label(s) of those
leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z

<!-- page 466 -->

Answer (Alphanumeric):
Answer
Accepted Answer : B,E

[98] Source: 06_BUNDLE 21_paper_4.pdf | Q#17 (ID: 6406531045482)

Question 17 :
6406531045482
Total Mark : 1.00 | Type : SA
Identify all the leaf nodes that do not affect the value of the game when played
perfectly, and enter the label(s) of those leaf nodes in alphabetical order.
Enter a comma separated list of node labels in alphabetical order. NO SPACES,
TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS. Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E,G,H

[99] Source: 06_BUNDLE 21_paper_4.pdf | Q#29 (ID: 6406531045489)

Question 29 :
6406531045489
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

[100] Source: 07_BUNDLE 24_paper_1.pdf | Q#1 (ID: 640653904102)

Question 1 : 640653904102
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0100 #2](../images/q0100/q0100_p466_02.png)


[101] Source: 07_BUNDLE 24_paper_1.pdf | Q#3 (ID: 640653904104)

Question 3 : 640653904104
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 467 -->

SEARCH
SEARCH Based on the above data, answer the given subquestions.

![image q0101 #4](../images/q0101/q0101_p467_04.png)


[102] Source: 07_BUNDLE 24_paper_1.pdf | Q#14 (ID: 640653904115)

Question 14 : 640653904115
Total Mark : 0.00 | Type : COMPREHENSION
GAMES

GAMES Based on the above data, answer the given subquestions.

[103] Source: 07_BUNDLE 24_paper_1.pdf | Q#15 (ID: 640653904116)

Question 15 :
640653904116
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,G
G,J,K
D,E,F

<!-- page 468 -->

![image q0103 #3](../images/q0103/q0103_p468_03.png)


[104] Source: 07_BUNDLE 24_paper_1.pdf | Q#16 (ID: 640653904117)

Question 16 :
640653904117
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[105] Source: 07_BUNDLE 24_paper_1.pdf | Q#19 (ID: 640653904120)

Question 19 : 640653904120
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION

PROBLEM DECOMPOSITION

[106] Source: 07_BUNDLE 24_paper_1.pdf | Q#23 (ID: 640653904124)

Question 23 : 640653904124
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS

RULE BASED EXPERT SYSTEMS

[107] Source: 07_BUNDLE 24_paper_1.pdf | Q#24 (ID: 640653904125)

Question 24 :
640653904125
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105

<!-- page 469 -->

Minivan,103,106,108

[108] Source: 07_BUNDLE 24_paper_1.pdf | Q#27 (ID: 640653904128)

Question 27 : 640653904128
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING

AUTOMATED PLANNING Based on the above data, answer the given
subquestions.

[109] Source: 07_BUNDLE 24_paper_2.pdf | Q#1 (ID: 640653907202)

Question 1 : 640653907202
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[110] Source: 07_BUNDLE 24_paper_2.pdf | Q#15 (ID: 640653907216)

Question 15 :
640653907216
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,B
A,D,I
D,G,H
C,H,K

![image q0110 #1](../images/q0110/q0110_p469_01.png)


[111] Source: 07_BUNDLE 24_paper_2.pdf | Q#16 (ID: 640653907217)

<!-- page 470 -->

Question 16 :
640653907217
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : I,J

[112] Source: 07_BUNDLE 24_paper_2.pdf | Q#24 (ID: 640653907225)

Question 24 :
640653907225
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

[113] Source: 07_BUNDLE 24_paper_3.pdf | Q#1 (ID: 640653906763)

Question 1 : 640653906763
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0113 #4](../images/q0113/q0113_p470_04.png)


[114] Source: 07_BUNDLE 24_paper_3.pdf | Q#15 (ID: 640653906777)

<!-- page 471 -->

Question 15 :
640653906777
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,B
A,D,I
D,G,H
C,H,K

![image q0114 #1](../images/q0114/q0114_p471_01.png)


[115] Source: 07_BUNDLE 24_paper_3.pdf | Q#16 (ID: 640653906778)

Question 16 :
640653906778
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : I,J

[116] Source: 07_BUNDLE 24_paper_3.pdf | Q#24 (ID: 640653906786)

Question 24 :
640653906786
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

[117] Source: 07_BUNDLE 24_paper_4.pdf | Q#1 (ID: 640653907760)

Question 1 : 640653907760
Total Mark : 0.00 | Type : MCQ

<!-- page 472 -->

THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0117 #3](../images/q0117/q0117_p472_03.png)


[118] Source: 07_BUNDLE 24_paper_4.pdf | Q#3 (ID: 640653907762)

Question 3 : 640653907762
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH
SEARCH Based on the above data, answer the given subquestions.

![image q0118 #2](../images/q0118/q0118_p472_02.png)


[119] Source: 07_BUNDLE 24_paper_4.pdf | Q#14 (ID: 640653907773)

Question 14 : 640653907773
Total Mark : 0.00 | Type : COMPREHENSION

<!-- page 473 -->

GAMES

GAMES Based on the above data, answer the given subquestions.

[120] Source: 07_BUNDLE 24_paper_4.pdf | Q#15 (ID: 640653907774)

Question 15 :
640653907774
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,G
G,J,K
D,E,F

![image q0120 #1](../images/q0120/q0120_p473_01.png)


[121] Source: 07_BUNDLE 24_paper_4.pdf | Q#16 (ID: 640653907775)

Question 16 :
640653907775
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[122] Source: 07_BUNDLE 24_paper_4.pdf | Q#19 (ID: 640653907778)

Question 19 : 640653907778
Total Mark : 0.00 | Type : COMPREHENSION
PROBLEM DECOMPOSITION

PROBLEM DECOMPOSITION

[123] Source: 07_BUNDLE 24_paper_4.pdf | Q#23 (ID: 640653907782)

<!-- page 474 -->

Question 23 : 640653907782
Total Mark : 0.00 | Type : COMPREHENSION
RULE BASED EXPERT SYSTEMS

RULE BASED EXPERT SYSTEMS

[124] Source: 07_BUNDLE 24_paper_4.pdf | Q#24 (ID: 640653907783)

Question 24 :
640653907783
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
Luxury-Car,104,107
Minivan,103,106
Truck,101,102,105
Minivan,103,106,108

[125] Source: 07_BUNDLE 24_paper_4.pdf | Q#27 (ID: 640653907786)

Question 27 : 640653907786
Total Mark : 0.00 | Type : COMPREHENSION
AUTOMATED PLANNING

AUTOMATED PLANNING Based on the above data, answer the given
subquestions.

[126] Source: 08_BUNDLE 19_paper_1.pdf | Q#1 (ID: 640653815666)

Question 1 : 640653815666
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0126 #3](../images/q0126/q0126_p474_03.png)


[127] Source: 08_BUNDLE 19_paper_1.pdf | Q#3 (ID: 640653815668)

Question 3 : 640653815668
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH
SEARCH

<!-- page 475 -->

![image q0127 #2](../images/q0127/q0127_p475_02.png)


[128] Source: 08_BUNDLE 19_paper_1.pdf | Q#15 (ID: 640653815680)

Question 15 :
640653815680
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,H
D,F,G
E,I,J

![image q0128 #1](../images/q0128/q0128_p475_01.png)


[129] Source: 08_BUNDLE 19_paper_1.pdf | Q#16 (ID: 640653815681)

Question 16 :
640653815681
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

<!-- page 476 -->

[130] Source: 08_BUNDLE 19_paper_1.pdf | Q#24 (ID: 640653815689)

Question 24 :
640653815689
Total Mark : 1.00 | Type : MCQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,105
R2,103,106
R4,102,103
R5,102

[131] Source: 08_BUNDLE 19_paper_2.pdf | Q#1 (ID: 640653815273)

Question 1 : 640653815273
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0131 #1](../images/q0131/q0131_p476_01.png)


[132] Source: 08_BUNDLE 19_paper_2.pdf | Q#3 (ID: 640653815275)

Question 3 : 640653815275
Total Mark : 0.00 | Type : COMPREHENSION

SEARCH
SEARCH

![image q0132 #1](../images/q0132/q0132_p476_01.png)


[133] Source: 08_BUNDLE 19_paper_2.pdf | Q#15 (ID: 640653815287)

<!-- page 477 -->

Question 15 :
640653815287
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,H
D,F,G
E,I,J

![image q0133 #4](../images/q0133/q0133_p477_04.png)


[134] Source: 08_BUNDLE 19_paper_2.pdf | Q#16 (ID: 640653815288)

Question 16 :
640653815288
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[135] Source: 08_BUNDLE 19_paper_2.pdf | Q#24 (ID: 640653815296)

Question 24 :
640653815296
Total Mark : 1.00 | Type : MCQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,105
R2,103,106
R4,102,103

R5,102

[136] Source: 08_BUNDLE 19_paper_3.pdf | Q#1 (ID: 640653821131)

<!-- page 478 -->

Question 1 : 640653821131
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[137] Source: 08_BUNDLE 19_paper_3.pdf | Q#3 (ID: 640653821133)

Question 3 : 640653821133
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH

SEARCH

![image q0137 #3](../images/q0137/q0137_p478_03.png)


[138] Source: 08_BUNDLE 19_paper_3.pdf | Q#15 (ID: 640653821145)

Question 15 :
640653821145
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,H
D,F,G
E,I,J

<!-- page 479 -->

![image q0138 #3](../images/q0138/q0138_p479_03.png)


[139] Source: 08_BUNDLE 19_paper_3.pdf | Q#16 (ID: 640653821146)

Question 16 :
640653821146
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical
order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[140] Source: 08_BUNDLE 19_paper_3.pdf | Q#24 (ID: 640653821154)

Question 24 :
640653821154
Total Mark : 1.00 | Type : MCQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,105
R2,103,106
R4,102,103
R5,102

[141] Source: 08_BUNDLE 19_paper_4.pdf | Q#1 (ID: 640653820750)

Question 1 : 640653820750
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 480 -->

[142] Source: 08_BUNDLE 19_paper_4.pdf | Q#3 (ID: 640653820752)

Question 3 : 640653820752
Total Mark : 0.00 | Type : COMPREHENSION
SEARCH

SEARCH

![image q0142 #2](../images/q0142/q0142_p480_02.png)


[143] Source: 08_BUNDLE 19_paper_4.pdf | Q#15 (ID: 640653820764)

Question 15 :
640653820764
Total Mark : 1.00 | Type : MSQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,C
A,D,H
D,F,G
E,I,J

![image q0143 #2](../images/q0143/q0143_p480_02.png)


[144] Source: 08_BUNDLE 19_paper_4.pdf | Q#16 (ID: 640653820765)

Question 16 :
640653820765
Total Mark : 1.00 | Type : SA
List the leaf nodes in the best strategy for MAX. Enter the node labels in
alphabetical order. Enter a comma separated list of node labels in alphabetical

<!-- page 481 -->

order. NO SPACES, TABS, DOTS, BRACKETS OR EXTRANEOUS CHARACTERS.
Answer format: X,Y,Z
Answer (Alphanumeric):
Answer
Accepted Answer : D,E

[145] Source: 08_BUNDLE 19_paper_4.pdf | Q#24 (ID: 640653820773)

Question 24 :
640653820773
Total Mark : 1.00 | Type : MCQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,105
R2,103,106
R4,102,103
R5,102

[146] Source: 09_BUNDLE 10_paper_1.pdf | Q#1 (ID: 640653701382)

Question 1 : 640653701382
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0146 #3](../images/q0146/q0146_p481_03.png)


[147] Source: 09_BUNDLE 10_paper_1.pdf | Q#15 (ID: 640653701396)

Question 15 :
640653701396
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,D,G
D,E
E,F

<!-- page 482 -->

G,H,I

![image q0147 #1](../images/q0147/q0147_p482_01.png)


[148] Source: 09_BUNDLE 10_paper_1.pdf | Q#24 (ID: 640653701405)

Question 24 :
640653701405
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

![image q0148 #2](../images/q0148/q0148_p482_02.png)


[149] Source: 09_BUNDLE 10_paper_2.pdf | Q#1 (ID: 640653696508)

Question 1 : 640653696508
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH

<!-- page 483 -->

METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[150] Source: 09_BUNDLE 10_paper_2.pdf | Q#15 (ID: 640653696522)

Question 15 :
640653696522
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,D,G
D,E
E,F
G,H,I

![image q0150 #1](../images/q0150/q0150_p483_01.png)


[151] Source: 09_BUNDLE 10_paper_2.pdf | Q#24 (ID: 640653696531)

Question 24 :
640653696531
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

<!-- page 484 -->

![image q0151 #1](../images/q0151/q0151_p484_01.png)


[152] Source: 09_BUNDLE 10_paper_3.pdf | Q#1 (ID: 640653696103)

Question 1 : 640653696103
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[153] Source: 09_BUNDLE 10_paper_3.pdf | Q#15 (ID: 640653696117)

Question 15 :
640653696117
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,D,G
D,E
E,F
G,H,I

<!-- page 485 -->

![image q0153 #3](../images/q0153/q0153_p485_03.png)


[154] Source: 09_BUNDLE 10_paper_3.pdf | Q#24 (ID: 640653696126)

Question 24 :
640653696126
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

![image q0154 #2](../images/q0154/q0154_p485_02.png)


[155] Source: 09_BUNDLE 10_paper_4.pdf | Q#1 (ID: 640653698856)

Question 1 : 640653698856
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE

<!-- page 486 -->

CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[156] Source: 09_BUNDLE 10_paper_4.pdf | Q#15 (ID: 640653698870)

Question 15 :
640653698870
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,D,G
D,E
E,F
G,H,I

![image q0156 #1](../images/q0156/q0156_p486_01.png)


[157] Source: 09_BUNDLE 10_paper_4.pdf | Q#24 (ID: 640653698879)

Question 24 :
640653698879
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

<!-- page 487 -->

![image q0157 #2](../images/q0157/q0157_p487_02.png)


[158] Source: 09_BUNDLE 10_paper_5.pdf | Q#1 (ID: 640653698463)

Question 1 : 640653698463
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[159] Source: 09_BUNDLE 10_paper_5.pdf | Q#15 (ID: 640653698477)

Question 15 :
640653698477
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,D,G
D,E
E,F
G,H,I

<!-- page 488 -->

![image q0159 #2](../images/q0159/q0159_p488_02.png)


[160] Source: 09_BUNDLE 10_paper_5.pdf | Q#24 (ID: 640653698486)

Question 24 :
640653698486
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,107
R2,102,104
R3,103,106
R4,101,105
R2,102,103
R3,104,106

![image q0160 #2](../images/q0160/q0160_p488_02.png)


[161] Source: 09_BUNDLE 10_paper_6.pdf | Q#1 (ID: 640653699663)

Question 1 : 640653699663
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE

<!-- page 489 -->

CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0161 #2](../images/q0161/q0161_p489_02.png)


[162] Source: 09_BUNDLE 10_paper_6.pdf | Q#15 (ID: 640653699677)

Question 15 :
640653699677
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,B,C
A,B
A,D,G
G,H,I

![image q0162 #2](../images/q0162/q0162_p489_02.png)


[163] Source: 09_BUNDLE 10_paper_6.pdf | Q#24 (ID: 640653699686)

Question 24 :
640653699686

<!-- page 490 -->

Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

![image q0163 #1](../images/q0163/q0163_p490_01.png)


[164] Source: 09_BUNDLE 10_paper_7.pdf | Q#1 (ID: 640653699250)

Question 1 : 640653699250
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH METHODS FOR PROBLEM
SOLVING (COMPUTER
BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM
THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE
TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[165] Source: 09_BUNDLE 10_paper_7.pdf | Q#15 (ID: 640653699264)

Question 15 : 640653699264
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,B,C
A,B
A,D,G
G,H,I

[166] Source: 09_BUNDLE 10_paper_7.pdf | Q#24 (ID: 640653699273)

Question 24 : 640653699273
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :

<!-- page 491 -->

R1,205,206
R2,209
R3,204,207
R4,203,208
R1,203,206
R4,205,208

![image q0166 #1](../images/q0166/q0166_p491_01.png)


[167] Source: 10_BUNDLE 11_paper_1.pdf | Q#1 (ID: 640653614388)

Question 1 : 640653614388
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0167 #1](../images/q0167/q0167_p491_01.png)


<!-- page 492 -->

[168] Source: 10_BUNDLE 11_paper_1.pdf | Q#14 (ID: 640653614401)

Question 14 :
640653614401
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?
OPTIONS :
A,F

A,B,D,F
A,D,E
B,D,F

![image q0168 #2](../images/q0168/q0168_p492_02.png)


[169] Source: 10_BUNDLE 11_paper_1.pdf | Q#23 (ID: 640653614410)

Question 23 :
640653614410
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

<!-- page 493 -->

![image q0169 #2](../images/q0169/q0169_p493_02.png)


[170] Source: 10_BUNDLE 11_paper_2.pdf | Q#1 (ID: 640653614018)

Question 1 : 640653614018
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH METHODS FOR PROBLEM
SOLVING (COMPUTER
BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR
HALL TICKET TO CONFIRM
THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE
TOP FOR THE
SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[171] Source: 10_BUNDLE 11_paper_2.pdf | Q#14 (ID: 640653614031)

Question 14 : 640653614031
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for the MAX player?

OPTIONS :
A,F
A,B,D,F
A,D,E
B,D,F

<!-- page 494 -->

![image q0171 #2](../images/q0171/q0171_p494_02.png)


[172] Source: 10_BUNDLE 11_paper_2.pdf | Q#23 (ID: 640653614040)

Question 23 : 640653614040
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
R1,103,109,110
R2,101,103,106
R3,102,105,107,108
R3,101,104,106,108

[173] Source: 11_BUNDLE 22_paper_1.pdf | Q#1 (ID: 640653565028)

Question 1 : 640653565028
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : AI: SEARCH
METHODS FOR PROBLEM SOLVING (COMPUTER BASED EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL
TICKET TO CONFIRM THE SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE
CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 495 -->

![image q0173 #1](../images/q0173/q0173_p495_01.png)


[174] Source: 11_BUNDLE 22_paper_1.pdf | Q#14 (ID: 640653565041)

Question 14 :
640653565041
Total Mark : 1.00 | Type : MCQ
Which of the following is a strategy for MAX?
OPTIONS :
A,B
A,B,E,F,I,J
F,H
A,E,I,K

[175] Source: 11_BUNDLE 22_paper_1.pdf | Q#23 (ID: 640653565050)

Question 23 :
640653565050
Total Mark : 1.00 | Type : MSQ
Which of the following rule-data tuples are in the conflict-set?
OPTIONS :
F1-Car,104,107,109
Luxury-Car,103,106,108
Truck,101,102,105
Truck,101,103,106

<!-- page 496 -->

![image q0175 #1](../images/q0175/q0175_p496_01.png)


