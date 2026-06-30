% Prolog program to find factorial of a whole number


factorial_aux(0, X).
factorial_aux(1, X).

factorial_aux(X, Y) :- 
    A is X-1,
    factorial_aux(A, Y1),
    Y is Y1*X.


factorial(X) :- X < 0, write("Enter a non-negative number."), nl.

factorial(0) :- write(1), nl.

factorial(X) :- Y is 1, factorial_aux(X, Y),  write(Y), nl.
