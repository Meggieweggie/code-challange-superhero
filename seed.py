from app import app, db, Hero, Power, HeroPower

def populate_database():
    with app.app_context():
        HeroPower.query.delete()
        Hero.query.delete()
        Power.query.delete()
        
        kamala = Hero(name="Kamala Khan", super_name="Ms. Marvel")
        doreen = Hero(name="Doreen Green", super_name="Squirrel Girl")
        gwen = Hero(name="Gwen Stacy", super_name="Spider-Gwen")
        janet = Hero(name="Janet Van Dyne", super_name="The Wasp")
        wanda = Hero(name="Wanda Maximoff", super_name="Scarlet Witch")
        carol = Hero(name="Carol Danvers", super_name="Captain Marvel")
        jean = Hero(name="Jean Grey", super_name="Dark Phoenix")
        ororo = Hero(name="Ororo Munroe", super_name="Storm")
        kitty = Hero(name="Kitty Pryde", super_name="Shadowcat")
        elektra = Hero(name="Elektra Natchios", super_name="Elektra")
        
        db.session.add(kamala)
        db.session.add(doreen)
        db.session.add(gwen)
        db.session.add(janet)
        db.session.add(wanda)
        db.session.add(carol)
        db.session.add(jean)
        db.session.add(ororo)
        db.session.add(kitty)
        db.session.add(elektra)
        
        strength = Power(name="super strength", description="gives the wielder super-human strengths")
        flight = Power(name="flight", description="gives the wielder the ability to fly through the skies at supersonic speed")
        senses = Power(name="super human senses", description="allows the wielder to use her senses at a super-human level")
        elastic = Power(name="elasticity", description="can stretch the human body to extreme lengths")
        
        db.session.add(strength)
        db.session.add(flight)
        db.session.add(senses)
        db.session.add(elastic)
        
        db.session.commit()
        
        kamala_flight = HeroPower(strength="Strong", hero_id=1, power_id=2)
        doreen_strength = HeroPower(strength="Average", hero_id=2, power_id=1)
        gwen_senses = HeroPower(strength="Weak", hero_id=3, power_id=3)
        
        db.session.add(kamala_flight)
        db.session.add(doreen_strength)
        db.session.add(gwen_senses)
        
        db.session.commit()
        print("Database populated with heroes and powers!")

if __name__ == '__main__':
    populate_database()