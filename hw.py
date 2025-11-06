class State:
    def is_goal(self):
        raise NotImplementedError
    
    
    def equals(self):
        raise NotImplementedError 
    
    
    def copy(self):
        raise NotImplementedError # this make copy of state when we want move on tree we just move on a copy of state not a real state

    
class Problem:
    
    def __init__(self,init_state,goal_state):
        self.init_state=init_state
        self.goal_state=goal_state
        
    def actions(self,state):
        raise NotImplementedError
    
    def resultaction(self,state):
        raise NotImplementedError
    
    def goaltest(self,state):
        raise NotImplementedError
    


class TowerOfHanoiState(State):
    #init the pegs for each state
    def __init__(self,pegs):
        self.pegs=pegs 
    
    #init the goal state
    def is_goal(self):
        total_disk=0
        for peg in self.pegs:
            total_disk+=len(peg)
        return len(self.pegs[-1]) == total_disk
    
    #check the two state is same
    def equals(self,othe):
        return self.pegs==self.other
    
    #make copy of each state to move on the copy not on original state
    def copy(self):
        new_pegs=[]
        for peg in self.pegs:
            new_pegs.append(peg[:])
        return TowerOfHanoiState(new_pegs)
    
    def __str__(self):
        return str(self.pegs)
    
    
    
    
class TowerOfHanoiProblem(Problem):
    
    
    def __init__(self,numberofDisks):
        initial_pegs=[[]for i in range(3)]
        
        #initial disks on the main pegs 
        for disk in range(1,numberofDisks+1): 
            initial_pegs[0].append((numberofDisks+1)-disk)
            
        #initial the goal state we want to reach at    
        goal_pegs=[[]for i in range(3)]
        for disk in range(1,numberofDisks+1):
            goal_pegs[2].append((numberofDisks+1)-disk)
            
        #give the init_state and goal_state to state class and make a copy of them 
        Problem.__init__(self,
                         TowerOfHanoiState(initial_pegs),
                         TowerOfHanoiState(goal_pegs))
        
    # this function gives us all action we can do in present state
    def actions(self,state):
        moves=[] #init all actions
        
        #this for is move on the peg we want try to pick a disk from it ==>init:(from peg)
        for i in range(3):
            # this say if peg have no disk continue
            if len(state.pegs[i]) == 0:
                continue
            # else init top disk for a peg have disk 
            top_disk=state.pegs[i][-1]
            #this for init the peg we want add the disk ===>init:(to peg)
            for j in range(3):
                if i==j: #if pick up peg was equal to peg we want add disk continue
                    continue
                # else if (to peg) was Null or the pick up disk was smaller than (add peg) the action append in the moves
                if len(state.pegs[j])== 0 or state.pegs[j][-1]>top_disk:                                                                        
                    moves.append((i,j))
        #return all valid moves 
        return moves
    
    
    #the result of selected action give us a new state(actually the next state of the current) 
    def result(self,state,action):
        from_peg, to_peg = action
        new_state=state.copy()
        disk=new_state.pegs[from_peg].pop()
        new_state.pegs[to_peg].append(disk)
        return new_state
    
    # check the current state is the goal state or not
    def goal_test(self,state):
        return state.equals(self.goal_state)
