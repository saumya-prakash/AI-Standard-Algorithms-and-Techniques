% A, B and C belong to the Himalayan club
himalayan(a).
himalayan(b).
himalayan(c).


% Every member in the club is either a mountain climber or a skier or both
himalayan(X) :- not(mountain_climber(X)), not(skier(X)), !, fail.
himalayan(X).



% A likes whatever B dislikes
likes(a, X) :- not(likes(b, X)).

% A dislikes whatever B likes
likes(a, X) :- likes(b, X), !, fail.
likes(a, X).


% A likes rain and snow
likes(a, rain).
likes(a, snow).

% No mountain climber likes rain
mountain_climber(X) :- likes(X, rain), !, fail.
mountain_climber(X).


% Every skier likes snow.
skier(X) :- not(likes(X, snow)), !, fail.
skier(X).


% The query: A member who is a mountain climber but not a skier
answer(X) :- himalayan(X), mountain_climber(X), not(skier(X)), !.