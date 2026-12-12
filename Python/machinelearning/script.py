import matplotlib.pyplot as plt
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from pybaseball import statcast_batter


player_id = [592450, 514888, 120074]

aaron_judge = statcast_batter('1900-01-01', '2020-12-31', 592450)
jose_altuve = statcast_batter('1900-01-01', '2020-12-31', 514888)
david_ortiz = statcast_batter('1900-01-01', '2020-12-31', 120074)

players = [aaron_judge, jose_altuve, david_ortiz]


def strike_zones(player_data, test_g, test_c):
    fig, ax = plt.subplots()

    # clean up the data
    player_data.type = player_data.type.map({'S': 1, 'B': 0})

    player_data = player_data.dropna(subset=['type', 'plate_x', 'plate_z'])
    plt.scatter(player_data.plate_x, player_data.plate_z, c=player_data.type,
                cmap=plt.cm.get_cmap('coolwarm'), alpha=0.25)
    training_set, validation_set = train_test_split(player_data, random_state=1)
    classifier = SVC(gamma=test_g, C=test_c)
    classifier.fit(training_set[['plate_x', 'plate_z']], training_set.type)
    print(classifier.score(validation_set[['plate_x', 'plate_z']], validation_set.type))
    ax.set_ylim(-2, 6)
    ax.set_xlim(-3, 3)
    plt.show()


def find_best_gamma_c(player_data):
    best = 0
    for i in range(1, 101):
        for j in range(1, 101):
            classifier = SVC(gamma=i, C=j)
            training_set, validation_set = train_test_split(player_data, random_state=1)
            classifier.fit(training_set[['plate_x', 'plate_z']], training_set.type)
            new_score = classifier.score(validation_set[['plate_x', 'plate_z']], validation_set.type)
            if new_score > best:
                best = new_score
    return best


for player in players:
    strike_zones(player, 1, 1)
