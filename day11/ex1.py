
with open("day11/data.txt", "r") as file:
    data = file.read()
    stones = [int(num) for num in data.split()]
    

class BlinkingAndMagicalStones:
    
    def __init__(self, stones):
        self.stones = stones
        self.known_stones = {} # stock known result of self.blink(stone, Nblinks) couples

    def blink(self, stone, Nblinks):
        # Return Nstones = number of stones resulting after Nblinks
              
        stone_str = str(stone)
        Ndigits = len(stone_str)
        
        if (stone, Nblinks) in self.known_stones:
            return self.known_stones[(stone, Nblinks)] 
               
        elif Nblinks == 0:
            Nstones =  1 
                  
        elif stone == 0:
            newstone = 1
            Nstones = self.blink(newstone, Nblinks-1)  
                
        elif Ndigits % 2  == 0:
            left_stone = int(stone_str[: Ndigits//2])
            right_stone = int(stone_str[Ndigits//2:])
            Nstones = self.blink(left_stone, Nblinks-1) + self.blink(right_stone, Nblinks -1)   
               
        else:
            newstone = 2024*stone
            Nstones = self.blink(newstone, Nblinks -1)
            
        if (stone, Nblinks) not in self.known_stones:
            self.known_stones[(stone, Nblinks)] = Nstones
        
        return Nstones
            
    def counting_stones(self, Nblinks):
            Nblocks = 0
            for stone in self.stones:
                Nblocks += self.blink(stone, Nblinks)
            print(len(self.known_stones))
            # with open("day11/known_stones.txt", "w") as file:    
            #     for key, value in self.known_stones.items():
            #         file.write(f"Key: {key}, Value: {value}\n")
            return Nblocks
                
myclass = BlinkingAndMagicalStones(stones)
print(myclass.counting_stones(100))