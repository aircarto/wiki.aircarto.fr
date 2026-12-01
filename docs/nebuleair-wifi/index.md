# NebuleAir WiFi

![Logo NebuleAir](https://aircarto.fr/images/NebuleAir/LogoNebuleAir.png)

## Présentation

Le NebuleAir WiFi est un capteur de qualité de l'air connecté en WiFi.

## Caractéristiques

- **Microcontrôleur** : ESP32
- **Capteur de particules fines** : NextPM (fabricant : Tera Sensor) - mesure des PM1, PM2.5 et PM10

## Configuration WiFi

Au démarrage, le capteur crée un réseau WiFi temporaire pour permettre sa configuration.

1. **Connectez-vous au réseau WiFi** du capteur :
    - Nom du réseau : `nebuleair-xxxxx`
    - Mot de passe : `nebuleaircfg`

    !!! warning "Réseau temporaire"
        Ce réseau n'est actif que quelques minutes après le démarrage du capteur.

2. **Accédez à la page de configuration** en ouvrant votre navigateur à l'adresse : [http://192.168.4.1/](http://192.168.4.1/)

    ![Page de configuration WiFi](https://nebuleair.fr/img/config1.PNG)

3. **Sélectionnez votre réseau WiFi domestique** et entrez le mot de passe
4. Cliquez sur **Sauvegarder et redémarrer**
5. Le capteur redémarre et se connecte à votre réseau WiFi. Le réseau `nebuleair-xxxxx` disparaît.

### Accès aux données

Une fois connecté, rendez-vous sur [Mon NebuleAir](https://nebuleair.fr/monNebuleAir.html) avec :

- Le **nom du capteur** et le **token** gravés sur le plexiglass de l'appareil

### Géolocalisation

Depuis l'interface Mon NebuleAir, géolocalisez votre capteur via l'onglet dédié :

- Entrez une adresse ou déplacez manuellement le marqueur sur la carte
- Validez la localisation pour que le capteur apparaisse sur [OpenAirMap](https://openairmap.fr)

## Installation

Le NebuleAir WiFi peut être fixé de deux manières à l'aide de colliers de serrage :

### Fixation horizontale

Utilisez deux colliers de serrage sur les attaches latérales (haut droit et haut gauche).

![Fixation horizontale](https://nebuleair.fr/img/nebuleAirFixation_horizontale.jpg)

### Fixation verticale

Utilisez deux colliers de serrage sur les attaches centrales.

![Fixation verticale](https://nebuleair.fr/img/nebuleAirFixation_verticale.jpg)

## Entretien et dépannage

![Sonde PM encrassée](../assets/images/NEXTPM_dust01.jpg)

### Mesures PM anormalement élevées

Si le capteur délivre des mesures de particules fines (PM) anormalement élevées — par exemple des pics à plus de 1000 µg/m³, ou des valeurs qui plafonnent très haut — il s'agit très probablement d'un **encrassement trop important de la sonde PM** qui vient altérer la mesure.

!!! warning "Un encrassement fausse la mesure"
    De la poussière, des insectes ou des toiles d'araignée à l'intérieur du capteur perturbent la mesure optique des particules et provoquent des valeurs erronées, sans rapport avec la qualité de l'air réelle.

Pour y remédier, **ouvrez le capteur** et procédez au nettoyage :

1. **Retirez tous les corps étrangers** : insectes, toiles d'araignée et grosses poussières présents à l'intérieur du boîtier et autour de la sonde.

    ![Retrait des corps étrangers](../assets/images/NEXTPM_dust_1.jpg)

2. **Nettoyez la grille en toile** avec les mains ou avec un chiffon. Vous pouvez également la passer sous l'eau, puis la laisser bien sécher avant de la remettre en place.

    ![Nettoyage de la grille en toile](../assets/images/NextPMdust3.jpg)
3. **Signalez les mesures erronées sur [Mon NebuleAir](https://nebuleair.fr/monNebuleAir.html)** : indiquez que les mesures concernées proviennent d'un dysfonctionnement du capteur et non d'une mesure effective de la qualité de l'air.

    ![Signalement d'un défaut capteur sur Mon NebuleAir](../assets/images/context_defautCapteur.png)

### Remplacement de la sonde NextPM

Si les mesures PM restent anormales après un nettoyage, ou si la sonde ne remonte plus de mesures, la sonde NextPM peut être remplacée. Seul outil nécessaire : une **clé ou un tournevis hexagonal (Allen) de 2 mm**, pour les vis M3 qui fixent les plaques de plexiglas sur le boîtier. **La sonde elle-même n'est pas vissée** : elle est maintenue en position par des **détrompeurs** dans le boîtier et par la **plaque de plexiglas** qui la bloque une fois le capteur refermé.

1. **Débranchez l'alimentation** du capteur.
2. **Ouvrez le capteur** en dévissant les vis M3 des plaques de plexiglas (clé hexagonale de 2 mm), comme pour le nettoyage.
3. **Retirez l'ancienne sonde** : soulevez-la hors de son logement, puis débranchez son câble.
4. **Branchez la nouvelle sonde** sur le même câble, puis placez-la dans son logement. Les détrompeurs ne permettent qu'une seule position : si la sonde ne rentre pas à plat, retournez-la plutôt que de forcer.
5. **Refermez le capteur** en remettant la plaque de plexiglas, qui maintient la sonde en place, puis revissez les vis M3 sans forcer (le boîtier est en plastique).
6. **Rebranchez l'alimentation** : la nouvelle sonde est reconnue automatiquement, aucun réglage n'est nécessaire. Vérifiez sur [Mon NebuleAir](https://nebuleair.fr/monNebuleAir.html) que les mesures PM remontent à nouveau.

!!! info "L'historique des mesures est conservé"
    Les mesures sont rattachées au capteur NebuleAir, pas à la sonde : changer la sonde NextPM ne fait perdre aucune donnée déjà enregistrée. Une sonde neuve peut toutefois donner des niveaux légèrement différents de l'ancienne, surtout si celle-ci était encrassée.
