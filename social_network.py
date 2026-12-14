"""Social Network Graph Implementation (`social_network.py`)."""


class Person:
    """Represents a user node in the social network graph."""

    def __init__(self, name):
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        """Add another `Person` instance to this person's friends list."""
        if isinstance(friend, Person) and friend is not self and friend not in self.friends:
            self.friends.append(friend)


class SocialNetwork:
    """Manages a bidirectional social graph using an adjacency list."""

    def __init__(self):
        self.people = {}

    def add_person(self, name):
        """Create a new `Person` and store it in `self.people` under `name`."""
        if not name or not str(name).strip():
            print("Person not added. Name cannot be empty.")
            return False

        clean_name = str(name).strip()
        if clean_name in self.people:
            print(f"Person '{clean_name}' already exists in the network.")
            return False

        self.people[clean_name] = Person(clean_name)
        return True

    def add_friendship(self, person1_name, person2_name):
        """Create a bidirectional friendship between two existing people."""
        if person1_name == person2_name:
            print(f"Friendship not created. '{person1_name}' cannot be friends with themselves.")
            return False

        if person1_name not in self.people:
            print(f"Friendship not created. {person1_name} doesn't exist!")
            return False

        if person2_name not in self.people:
            print(f"Friendship not created. {person2_name} doesn't exist!")
            return False

        person1 = self.people[person1_name]
        person2 = self.people[person2_name]
        person1.add_friend(person2)
        person2.add_friend(person1)
        return True

    def print_network(self):
        """Print each person and the names of all friends in their adjacency list."""
        if not self.people:
            print("The social network is currently empty.")
            return

        for name, person in self.people.items():
            friend_names = ", ".join(friend.name for friend in person.friends)
            print(f"{name} is friends with: {friend_names}")


if __name__ == "__main__":
    # Step 2 check: Person class
    alex = Person("Alex")
    jordan = Person("Jordan")
    print("Initial Alex friends:", alex.friends)
    alex.add_friend(jordan)
    print("Alex's first friend:", alex.friends[0].name)

    # Step 3 & 4 checks: SocialNetwork with 6 people, 9 valid friendships, and edge cases
    network = SocialNetwork()
    for member in ["Alex", "Jordan", "Morgan", "Taylor", "Casey", "Riley"]:
        network.add_person(member)

    print("\nPeople dictionary:", network.people)

    # Edge case: duplicate person
    network.add_person("Alex")

    # Add friendships (including a missing person edge case: "Johnny")
    network.add_friendship("Alex", "Jordan")
    network.add_friendship("Alex", "Morgan")
    network.add_friendship("Jordan", "Taylor")
    network.add_friendship("Jordan", "Johnny")
    network.add_friendship("Morgan", "Casey")
    network.add_friendship("Taylor", "Riley")
    network.add_friendship("Casey", "Riley")
    network.add_friendship("Morgan", "Riley")
    network.add_friendship("Alex", "Taylor")
    network.add_friendship("Casey", "Alex")

    print("\n--- Current Social Network ---")
    network.print_network()


"""
Design Memo (230 words):
A graph is the right structure for representing a social network because
friendships are dynamic, many-to-many, and bidirectional relationships among
people rather than rigid top-down hierarchies or sequential lists. In a graph,
each user is a node (Person) and each mutual connection is an edge, making it
natural for individuals to have varying numbers of friends, cycles, and shared
connections across the community.

A flat list cannot directly capture pairwise relationships without awkward
indexing or repeated scans, and a tree enforces a strict parent-child hierarchy
with a single root and no cycles or cross-branch links. Real-world social groups
routinely form cliques, bridges, and mutual friendships that violate tree
constraints, whereas an adjacency list stored inside a dictionary maps each
person's name to a Person object and their list of connected friends.

Using a dictionary of Person objects with adjacency lists gives O(1) average
lookup by name when adding people or creating friendships, while printing the
network takes O(V + E) time to visit every person (V) and iterate through all
friendship edges (E). One trade-off in this design is checking
`friend not in self.friends` inside `add_friend()`, which takes O(deg(v)) time
per friend addition to prevent duplicate entries in a person's friends list.
Another trade-off is memory: storing bidirectional references in both `friends`
lists duplicates edge information across both ends, but it makes traversing
either person's immediate connections fast and straightforward.
"""
