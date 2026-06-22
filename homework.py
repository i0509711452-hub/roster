# סעיף 1
import copy

define_agents=["Alpha","Bravo","Charlie", "Delata", "Ehco"]
print(define_agents[0],define_agents[-1])
# סעיף 3
print(define_agents[2])
# סעיף 4
print(define_agents[1:4])
# סעיף 5
define_agents.append("Faxtor")
print(define_agents)
# סעיף 6
define_agents.insert (2, "Zulu")
# סעיף 7
define_agents.remove("Bravo")
print(define_agents)
# סעיף 8
print(len(define_agents))
# סעיף 9
Scores=[42,17,95,8,61]
print(max(Scores),min(Scores))
# סעיף 10
define_agents_copy = define_agents.copy()
define_agents_copy[0] = "avi"
print(define_agents_copy)
print(define_agents)
