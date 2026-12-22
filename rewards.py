from pathlib import Path
import re

layouts=Path('work/res/layout')
hosts=0
for p in layouts.glob('*.xml'):
    s=p.read_text()
    if 'ru.mcdonalds.android.feature.vpn.VpnBannerFragment' not in s:
        continue
    hosts+=1
    def hide(m):
        t=re.sub(r' android:visibility="[^"]+"','',m[0])
        return t.replace('<androidx.fragment.app.FragmentContainerView ', '<androidx.fragment.app.FragmentContainerView android:visibility="gone" ')
    p.write_text(re.sub(r'<androidx.fragment.app.FragmentContainerView [^>]*VpnBannerFragment"[^>]*>',hide,s))
assert hosts==8
p=layouts/'feature_offers_layout_awards.xml'
s=p.read_text().replace('android:textColor="@color/white"', 'android:textColor="@color/text_primary"')
s=re.sub('android:textColor="[^"]+"(?= android:gravity="center" android:id="@id/tvAwardsCount")','android:textColor="#ffffffff"',s)
s=s.replace('app:tint="?textColorPrimaryDefault"','app:tint="@color/text_primary"')
p.write_text(s)
p=Path('work/res/drawable/feature_offers_awards_count_background.xml')
p.write_text(p.read_text().replace('?colorPrimary','@color/text_primary'))
p=layouts/'feature_offers_fragment_awards.xml'
s=p.read_text()
if 'ru.local.mcd.RewardNavigation' not in s:
    s,n=re.subn(r'(<androidx.appcompat.widget.Toolbar [^>]+)\s*/>',r'\1><ru.local.mcd.RewardNavigation android:layout_width="0dip" android:layout_height="0dip" android:importantForAccessibility="no" /></androidx.appcompat.widget.Toolbar>',s)
    assert n==1
    p.write_text(s)
p=Path('work/res/values/strings.xml')
p.write_text(p.read_text().replace('name="app_name">Макдоналдс<','name="app_name">Макдоналдс · Мод<'))
