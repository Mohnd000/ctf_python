class VideoGame:
    def __init__(self, title, price, developer, platform):
        self.title = title 
        self.price = price
        self.developer = developer
        self.platform = platform

    def print_description(self):
        print()
        print(f'{self.title} - Now only ${self.price}!!')
        print(f'Developed by {self.developer} for {self.platform}')



class PC_Game(VideoGame):
    def __init__(self, title, price, developer, platform, requirements):
        super().__init__(title, price, developer, platform)
        self.requirements = requirements 
        
    def print_description(self):
        super().print_description()
        print(f'Written by the renowned author {self.requirements}')
        




videogames = [
    PC_Game('Crysis 3', 500, 'Crytek', 'PC','Intel HD Graphics 4000 is not the right option')
    ]
  

#for videogame in videogames:
 #   videogame.print_description()
