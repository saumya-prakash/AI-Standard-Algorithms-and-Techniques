% A list containing 0 or more 'a's
a_star --> [].
a_star --> [a], a_star.

% A list containing 1 or more 'a's
a_plus --> [a].
a_plus --> [a], a_plus.



and(X, Y) :- X is 1, Y is 1.
or(X, Y) :- X is 1; Y is 1.

xor(X, Y) :- X is 1, Y is 0 ; X is 0, Y is 1.

nand(X, Y) :- not(and(X, Y)).
nor(X, Y) :- not(or(X, Y)).
xnor(X, Y) :- not(xor(X, Y)).


expr(X) --> ter(X).
expr([H|T]) --> ter(H), [^], expr(T).
ter(X) --> X, {var(X)}.

test(L, V) :- expr(V, L, []).