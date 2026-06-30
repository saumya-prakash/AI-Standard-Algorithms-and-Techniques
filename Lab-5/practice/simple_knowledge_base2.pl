sing_a_song(ananya).
listens_to_music(rohit).

listens_to_music(ananya) :- sing_a_song(ananya).
happy(ananya) :- sing_a_song(ananya).

happy(rohit) :- lsitens_to_music(rohit).
plays_guitar(rohit) :- listens_to_music(rohit).

% Some queries: 
% happy(ananya) --> returns true
% plays_a_guitar(ananya) --> returns false
% 

% likes(a, b).

% likes(X, Y) :- likes(Y, X).

% ask likes(b, a). --> stuck in an infinite loop
