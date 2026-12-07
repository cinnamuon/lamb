# this is the plan

How are we going to represent $\lambda x.x$?

**ALL brackets needed (important)**

```
( lam x . x )
```

How does one represent $\lambda x. \lambda y . x$

```
( lam x . ( lam y . x ) )
```

How does one represent $\lambda x. \lambda y . x \space a \space b $ i.e. $((\lambda x. \lambda y . x ) \space a) \space b$

```
( ( lam x . ( lam y . x ) ) a ) b
```

Kai's insigt!!!

We could run through the string from left to right

- Add one to a counter if an open bracket is found
- Remove one from the counter if a closed bracket is found
- When 0 is reached, the entire body is found

For example with `( ( lam x . ( lam y . x ) ) a ) b`

```
(1 - failed idea, but will be built from)

STEP 1
Make a counter for the brackets as we go

(   (   lam   x   .   (   lam   y   .   x   )   )   a   )   b
+1  +1                +1                    -1  -1      -1


STEP 2
Is there something to the right of the last bracket?
(remember that this happens continually as we process the statement)

IF NO, finished
IF YES, goto step 3

STEP 3
Store whatever is on the right of the bracket in a variable
```

```
(2)

example: ( ( lam x . ( lam y . x ) ) a ) b
aim:
    - Apply "a" first to "lam x . ( lam y . x )"
    - Apply "b" second to "lam y . a"
    - End result should be "a"

Some assumptions need to be made for this to work
    1.  The first lambda will always be the first evaluated
    ...

    - Count each open brackets as +1, closed as -1
    - When a lambda is reached, record the bracket counter as a baseline "baseline", and start considering the function as current string content
    - When a period is reached, start considering the body of the function as current string content
    - The body will be the entire expression until the "baseline" is returned to
    - The function will be the entire expression until the "baseline - 1" is returned to
    - After this point, start considering what will be applied to the function
    - The application will be the entire expression until the "baseline - 2" is reached

    The above is needed for one Beta-reduction

Work-through:

    (   (   lam   x   .   (   lam   y   .   x   )   )   a   )   b
    +1  +1                +1                    -1  -1      -1
0   1   2                 3                     2   1       0
            func start
            baseline=2
                      body start
                          [=====================]
        [===========================================]
                                                    appl. start
                                                    [=======] (brackets excluded)

```

```
note for later

in a full evaluation, many beta-reductions may be needed to get a desired answer

an "evaluate" function can be made that repeatedly makes beta reductions
IF the resultant statement is DIFFERENT to the input statement, the statement as a whole got reduced and therefore there may be more to reduce
IF the resultant statement is the SAME to the input statement, nothing has happened, no further reductions will make a difference, so the statement can be considered completely reduced and that can be returned as the evaluated statement
```
