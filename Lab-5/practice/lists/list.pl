% % To use the library functions,
% % :-use_module(library(lists)).   


% % contains(X, L) is true if the item X is in list L

% % X is the first member of the list L -> Good, we are done!
% contains(X, [X | _]).
% contains(X, [_ | T]) :- contains(X, T).

% % len(L, n) is true is n is the length of the list L
% len([], 0).

% len([_ | T], N) :- len(T, M), N is (M+1).


% % Iterative approach - accumulate and unify with R at the last
% len_it(L, R) :- len_it(L, 0, R).

% len_it([], C, C).
% len_it([_|T], C, R) :- 
%     C1 is C+1,
%     len_it(T, C1, R).


% % join(L1, L2, L3) is true if first arg joined with the second arg gives the third arg

% join([], L, L).

% % L1 splitted into H and T1
% join([H|T1], L2, [H|T3]) :- 
%     join(T1, L2, T3).


% % del_first(X, L, R) is true if R is obtained by removing the irem x form the list L
% del_first(X, [X|T], T).

% del_first(X, [H|T], [H|R]) :-
%     X \= H,
%     del_first(X, T, R).


% % del(X, L, R) is true if R is obtained after removing any instance of item x from the list L
% del(X, [H|T], T).

% del(X, [H|T], [H|R]) :-
%     del(X, T, R).


expr(X) --> symb(X).
expr(X) --> symb(Y), [=], expr(Z), {Y is 1, Z is 0}.
symb(X) --> [X], {var(X)}.