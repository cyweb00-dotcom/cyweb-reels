cd /tmp/hon
python3 runA.py 48 100; python3 runB.py 48 100; python3 runL.py 48 100; python3 runK.py mask; python3 runM.py 44 75; python3 runK.py anim 6 54 12 70
echo ALLDONE
mkdir -p out; for f in A B L M1 M2 M3; do convert r/$f.png -quality 95 out/$f.jpg; done; cp r/mask.png out/; for i in r/k0*.png; do convert $i -quality 95 out/$(basename $i .png).jpg; done; echo PICTURES READY
