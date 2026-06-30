female(pam).
female(liz).
female(pat).
female(ann).

male(jim).
male(bob).
male(tom).
male(peter).

parent(pam, bob).
parent(tom, bob).
parent(tom, liz).
parent(bob, ann).
parent(bob, pat).
parent(pat, jim).
parent(bob, peter).
parent(peter, jim).

mother(X, Y) :- parent(X, Y), female(X).
father(X, Y) :- parent(X, Y), male(X).

haschild(X) :- parent(X, _).    % parent(X, Y) also works

sister(X, Y) :- female(X), parent(Z, X), parent(Z, Y), X \== Y.
brother(X, Y) :- male(X), parent(Z, X), parent(Z, Y), X \== Y.

sibiling(X, Y) :- sister(X, Y) ; brother(X, Y).


grandparent(X, Y) :- parent(X, Z), parent(Z, Y).

grandfather(X, Y) :- grandparent(X, Y), male(X).
grandmother(X, Y) :- grandparent(X, Y), female(X).


uncle(X, Y) :- parent(Z, Y), brother(X, Z).
aunt(X, Y) :- parent(Z, Y), sister(X, Z).


% A recursive relationship
% If X is a parent of Z and Z is a predecessor of Y, then X is a predecessor of Y.
predecessor(X, Y) :- parent(X, Y).
predecessor(X, Y) :- parent(X, Z), predecessor(Z, Y).   

/*
NOTE: The order of predecessor() rules seems to be important.
*/


