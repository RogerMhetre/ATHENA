using TMPro;
using UnityEngine;
using System.Collections;
using UnityEngine.UI;
using UnityEngine.SceneManagement;

public class Scene3DialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    public GameObject brightLight;

    public GameObject mainNormal;
    public GameObject mainTableNormal;
    public GameObject mainTableWorried;
    public GameObject callFromFriend;

    public GameObject friendBedroomBG;
    public GameObject friendBedroomTalking;

    public GameObject mainHomePhoneCall;

    public GameObject browserError;
    public GameObject mainStandingWorried;
    public GameObject athenaAppear;

    private int dialogueIndex = 0;

    string[] dialogues =
{
    "Raj: Ahh! Damnn it was a pretty boring day….Ahh let me complete my assignments instead of wasting my time",

    "( Raj opens his laptop and starts working on his assignments)",

    "Raj: Aaai ggg!! Whats wrong with my laptop..Its dang slowww",

    "( Raj finds that some of his assignment files are missing)",

    "Raj: Waitt!!!! I did not delete these files.. Where the heck these files went.",

    "(Call from Rohan )",

    "Rohan : Helloo",

    "Raj: Heyy Broooo",

    "Rohan : Dudeee!!! What are you doing",

    "Raj:  Whatttt??",

    "Rohan : U have sent screenshots of ur Capstone Report to mee",

    "Raj:  What is happeingg!!! I am not doing thissss.. These are my private filess..I should see something before its too late",

    "Rohan : Yeaa Take caree broo",

    "Raj: Yess!! Bbye (Hangs up the call)",

    "( raj opens the college website)",

    "Raj:  Areyy yarr!!! Why this is so sloww",

    "Browser : Service unreachable",

    "Raj: Devaaa!!! What is happening with mee…My files are deleted.. My Project is leaked andd noww nowww I cannot access my college websiteeee….",

    "(The room shines with a bright lightttt ATHENA appears)"
};

    void Start()
    {
        UpdateDialogue();
    }

    void Update()
{
    // Go to the previous dialogue/frame
    if (Input.GetKeyDown(KeyCode.W))
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
        }

        return;
    }

    // Go to the next dialogue/frame
    if (Input.GetKeyDown(KeyCode.E))
    {
        dialogueIndex++;

        if (dialogueIndex < dialogues.Length)
        {
            UpdateDialogue();
        }
        else
        {
            SceneManager.LoadScene("Scene_1.1_AthenaCIA");
        }
    }
}


IEnumerator AthenaEntrance()
{
    Image light = brightLight.GetComponent<Image>();

    Color c = light.color;

    // Fade In
    while (c.a < 1f)
    {
        c.a += Time.deltaTime * 2f;
        light.color = c;
        yield return null;
    }

    yield return new WaitForSeconds(1.5f);

    athenaAppear.SetActive(true);

    // Fade Out
    while (c.a > 0f)
    {
        c.a -= Time.deltaTime * 2f;
        light.color = c;
        yield return null;
    }

    light.color = c;
}
    void UpdateDialogue()
{
    dialogueText.text = dialogues[dialogueIndex];

    mainNormal.SetActive(false);
    mainTableNormal.SetActive(false);
    mainTableWorried.SetActive(false);
    callFromFriend.SetActive(false);

    friendBedroomBG.SetActive(false);
    friendBedroomTalking.SetActive(false);

    mainHomePhoneCall.SetActive(false);

    browserError.SetActive(false);
    mainStandingWorried.SetActive(false);
    athenaAppear.SetActive(false);

    switch (dialogueIndex)
    {
        case 0:
            mainNormal.SetActive(true);
            break;

        case 1:
            mainTableNormal.SetActive(true);
            break;

        case 2:
        case 3:
        case 4:
            mainTableWorried.SetActive(true);
            break;

        case 5:
            callFromFriend.SetActive(true);
            break;

        // Friend speaking
        case 6:
        case 8:
        case 10:
        case 12:
            friendBedroomBG.SetActive(true);
            friendBedroomTalking.SetActive(true);
            break;

        // User speaking
        case 7:
        case 9:
        case 11:
        case 13:
            
            mainHomePhoneCall.SetActive(true);
            break;

        case 14:
        case 15:
            mainTableWorried.SetActive(true);
            break;

        case 16:
            browserError.SetActive(true);
            break;

        case 17:
            mainStandingWorried.SetActive(true);
            break;

        case 18:
            StartCoroutine(AthenaEntrance());
            break;
    }

    

}
}