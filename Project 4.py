import random
import matplotlib.pyplot as plt

class SpaceExplorer:

    def __init__(self, explorer_name):
        self.explorer_name = explorer_name

        self.planets = [
            "Mars",
            "Jupiter",
            "Saturn",
            "Neptune",
            "Venus"
        ]

        self.space_objects = [
            "Stars",
            "Moons",
            "Comets",
            "Asteroids"
        ]

        self.discoveries = []

        self.discovery_colors = []

        self.colors = [
            "red",
            "blue",
            "green",
            "purple",
            "orange",
            "yellow",
            "cyan"
        ]

    def explore_space(self):

        available_objects = self.planets + self.space_objects

        discovered_object = random.choice(available_objects)

        selected_color = random.choice(self.colors)

        self.discoveries.append(discovered_object)
        self.discovery_colors.append(selected_color)

        print("\nYou discovered something in space!")
        print("Space Object:", discovered_object)
        print("Discovery Color:", selected_color)
        print("Your discovery has been added to your collection!")

    def view_discoveries(self):

        print("\n========== YOUR DISCOVERIES ==========")

        if len(self.discoveries) == 0:
            print("You have not discovered anything yet.")

        else:
            for i in range(len(self.discoveries)):
                print(
                    str(i + 1) + ". " +
                    self.discoveries[i] +
                    " - Color: " +
                    self.discovery_colors[i]
                )

        print("======================================")

    def save_discoveries(self):

        file = open("space_discoveries.txt", "w")

        file.write("SPACE EXPLORER DISCOVERIES\n")
        file.write("===========================\n")
        file.write("Explorer Name: " + self.explorer_name + "\n\n")

        file.write("Discovered Space Objects:\n")

        if len(self.discoveries) == 0:
            file.write("No discoveries have been made yet.\n")

        else:
            for i in range(len(self.discoveries)):
                file.write(
                    str(i + 1) + ". " +
                    self.discoveries[i] +
                    " - Color: " +
                    self.discovery_colors[i] +
                    "\n"
                )

        file.close()

        print("\nYour discoveries have been saved!")
        print("File: space_discoveries.txt")

    def display_space_scene(self):

        print("\nPreparing your space scene...")

        rows = (len(self.discoveries) + 3) // 4

        if rows == 0:
            rows = 1

        figure_height = max(6, rows * 3)

        fig, ax = plt.subplots(figsize=(12, figure_height))

        fig.patch.set_facecolor("black")
        ax.set_facecolor("black")

        star_x = []
        star_y = []

        for i in range(50):
            star_x.append(random.uniform(-1, 10))
            star_y.append(random.uniform(-2, 3))

        ax.scatter(
            star_x,
            star_y,
            color="white",
            s=10
        )

        for i in range(len(self.discoveries)):

            x_position = (i % 4) * 3
            y_position = -(i // 4) * 3.5

            ax.scatter(
                x_position,
                y_position,
                color=self.discovery_colors[i],
                s=2200,
                edgecolors="white",
                linewidths=1.5
            )

            ax.text(
                x_position,
                y_position - 0.85,
                self.discoveries[i],
                color="white",
                fontsize=12,
                fontweight="bold",
                horizontalalignment="center"
            )

        if len(self.discoveries) == 0:
            ax.text(
                4.5,
                0,
                "No Discoveries Yet!",
                color="white",
                fontsize=20,
                horizontalalignment="center"
            )

        ax.set_title(
            self.explorer_name + "'s Space Exploration",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        ax.set_xlim(-1.5, 10.5)
        ax.set_ylim(-(rows * 3.5) - 1.5, 2)

        ax.axis("off")

        plt.tight_layout()
        plt.show()

    def play_game(self):

        while True:

            print("\n========== SPACE EXPLORER ==========")
            print("Welcome,", self.explorer_name)
            print("1. Explore Space")
            print("2. View Discoveries")
            print("3. Display Space Scene")
            print("4. Save and Quit")
            print("====================================")

            choice = input("Enter your choice (1-4): ")

            if choice == "1":

                self.explore_space()

            elif choice == "2":

                self.view_discoveries()

            elif choice == "3":

                self.display_space_scene()

            elif choice == "4":

                self.save_discoveries()

                self.display_space_scene()

                print("\n====================================")
                print("MISSION COMPLETE!")
                print("Thank you for exploring space,",
                      self.explorer_name + "!")
                print("Your discoveries have been saved.")
                print("====================================")

                break

            else:

                print("\nInvalid choice!")
                print("Please enter a number between 1 and 4.")

print("====================================")
print("       WELCOME TO SPACE EXPLORER")
print("====================================")

player_name = input("Enter your explorer name: ")

player = SpaceExplorer(player_name)

print("\nWelcome to your space mission,",
      player_name + "!")

print("Get ready to explore the universe!")

player.play_game()