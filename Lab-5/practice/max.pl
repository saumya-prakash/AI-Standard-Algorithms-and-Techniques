% Prolog program for printing maximum of 2 numbers

max(X, Y) :- ( (X >= Y, write(X)) ; (write(Y)) ), nl.